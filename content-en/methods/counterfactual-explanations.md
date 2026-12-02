---
title: Counterfactual Explanations
category: methods
subcategory: local-agnostic
chapter: 15
status: fleshed-out
tags: [contrastive-explanation, optimization, recourse, rashomon-effect]
updated: 2026-12-02
---


# Counterfactual Explanations

Source: Ch. 15 of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch15), [original](https://christophm.github.io/interpretable-ml-book/counterfactual.html))

## Core idea

A counterfactual explanation answers: "what's the smallest change to the feature values that would have
changed the prediction to some other, desired outcome?" The book frames counterfactual reasoning as a
distinctly human cognitive move — "if X had not occurred, Y would not have occurred" ("if I hadn't taken a sip
of hot coffee, I wouldn't have burned my tongue") — and treats a trained model's inputs as informal "causes" of
its prediction, even when the model itself encodes no real causal structure (that graph — inputs cause
prediction — is a convenient fiction for interpretation, not a claim about the world; a genuine causal claim
needs a genuine causal model). This is a direct, literal implementation of the **contrastive explanation**
principle from [[interpretability]] (Ch. 2): Miller's finding that humans ask "why this, instead of that?"
rather than "why this?" — counterfactuals *are* the "instead of that," made concrete as an actual alternative
data point rather than an abstract contrast against a dataset average (contrast this with [[shapley-values]],
which is contrastive against the average prediction over a *reference dataset* rather than against one
alternative instance — two different resolutions of the same Ch. 2 idea).

**Two worked scenarios frame the whole chapter.** Peter applies for a loan and is rejected by a bank's model;
the counterfactual question is the smallest change to income, credit-card count, age, etc. that would flip the
decision — e.g. "if Peter earned €10,000 more per year, he would get the loan," or "if he had fewer credit
cards and hadn't defaulted five years ago." Anna, a data scientist renting out her apartment, gets a rent
prediction of €900 when she expected €1,000+; playing with feature values she controls (pets allowed, window
insulation, floor type) she discovers that allowing pets and installing better-insulated windows would push the
prediction over €1,000 — useful, actionable knowledge, unlike the equally true but useless fact that the
apartment would also rent for more if it were 15 m² larger (a feature she can't change). Both examples make the
same point: a counterfactual is only useful to the extent it's about features the decision subject can actually
act on.

## What makes a *good* counterfactual

Four criteria, all in tension with each other:

1. **Validity** — the counterfactual instance actually produces (close to) the desired prediction. For
   classification, it's better to target a predicted *probability* than a hard class label — flipping a rare
   class from 2% to 10% may be achievable where forcing it past 50% is not.
2. **Proximity** — as few and as small changes to feature values as possible (e.g. Manhattan distance scaled by
   each feature's median absolute deviation, or Gower distance for mixed numeric/categorical data).
3. **[[sparsity|Sparsity]]** — change as *few features* as possible (the $L_0$ norm of the diff between $x$ and
   $x'$) — proximity alone doesn't guarantee this, since spreading a change across many features can have the
   same total distance as concentrating it in one.
4. **Plausibility** — the counterfactual instance itself should be realistic (not "10 rooms in 20 m²"), ideally
   close to the joint distribution of the observed data — e.g. increasing square meters should come with a
   plausible increase in room count, not an isolated jump in one feature.
5. (Often desirable, not always required) **Diversity** — multiple, meaningfully different counterfactuals so
   the decision subject can pick whichever change is actionable for them personally (Peter might not be able to
   double his income, but relocating cities plus a small raise might be within reach).

The naive baseline — trial-and-error, randomly perturbing features until the desired prediction appears — is
exactly what Anna does intuitively with her apartment; formal methods replace that with an explicit loss
function and optimizer.

## Mechanics

**Wachter et al. (2018)** — the original method — minimizes a two-term loss for a target outcome $y'$:

$$
L(\mathbf{x}, \mathbf{x}', y', \lambda) = \lambda \cdot (\hat{f}(\mathbf{x}') - y')^2 + d(\mathbf{x}, \mathbf{x}')
$$

The first term pulls the counterfactual's prediction toward the desired outcome $y'$; the second term keeps it
close to the original instance $\mathbf{x}$. The distance $d$ is a **Manhattan distance scaled by each
feature's inverse median absolute deviation (MAD)**:

$$
d(x,x') = \sum_{j=1}^p \frac{|x_j - x'_j|}{MAD_j}, \qquad MAD_j = \text{median}_i\left(|x_j^{(i)} - \text{median}_l(x_j^{(l)})|\right)
$$

MAD-scaling is chosen over the Euclidean distance for robustness to outliers, and it puts every feature on a
common scale — so it doesn't matter whether apartment size is measured in square meters or square feet.
$\lambda$ trades off "prediction matches $y'$" against "$\mathbf{x}'$ stays close to $\mathbf{x}$": a very large
$\lambda$ just returns whatever instance has the closest prediction to $y'$, regardless of distance. Rather than
pick $\lambda$ directly, Wachter et al. instead fix a **tolerance** $\epsilon$ for how far the counterfactual's
prediction may sit from $y'$ ($|\hat{f}(\mathbf{x}') - y'| \leq \epsilon$) and solve:

$$
\arg\min_{\mathbf{x}'} \max_{\lambda} L(\mathbf{x}, \mathbf{x}', y', \lambda)
$$

**Full recipe:**

1. Fix $\mathbf{x}$, desired outcome $y'$, tolerance $\epsilon$, and a low initial $\lambda$.
2. Sample a random instance as the initial counterfactual candidate.
3. Optimize the loss (Nelder-Mead if gradient-free; ADAM or similar if gradients are available) from that
   starting point.
4. While $|\hat{f}(\mathbf{x}') - y'| > \epsilon$: increase $\lambda$, re-optimize from the current
   counterfactual, keep the minimizer.
5. Repeat from a few different random starting points and return either the whole list of counterfactuals or
   the single best one.

**Weaknesses of Wachter et al.**: $d$ only encodes criteria 1–2 (validity, proximity) — it doesn't reward
sparsity (spreading a change across ten features costs the same as concentrating it in one) or plausibility
(unrealistic feature combinations aren't penalized at all), and it handles categorical features poorly (the
authors' own suggested fix — rerun separately per combination of categorical levels — explodes
combinatorially: six categorical features with ten levels each means a million reruns).

**Dandl et al. (2020)** fix this by optimizing all four criteria *simultaneously* as a multi-objective problem
$(o_1, o_2, o_3, o_4)$ with **no single weighted sum**:

- $o_1$ — distance of $\hat{f}(\mathbf{x}')$ from the desired outcome $y'$ (0 if already achieved).
- $o_2$ — Gower distance between $\mathbf{x}'$ and $\mathbf{x}$ (handles numeric and categorical features
  natively: normalized absolute difference for numeric, an indicator for "changed at all" for categorical).
- $o_3$ — the $L_0$ norm (count of changed features) — the explicit sparsity term Wachter et al. lacked.
- $o_4$ — average Gower distance from $\mathbf{x}'$ to its nearest neighbor in the observed data — an explicit
  plausibility term, again absent from Wachter et al.

This is solved with **NSGA-II** (Nondominated Sorting Genetic Algorithm; Deb et al. 2002), a genetic algorithm
run to repeated generations:

1. **Initialize** a population of candidate counterfactuals by randomly changing a few features relative to
   $\mathbf{x}$.
2. **Evaluate** every candidate on all four objectives.
3. **Select, recombine, mutate**: fitter candidates (lower objective values) are more likely to be picked as
   parents; pairs are recombined (average numeric features, cross over categorical ones) to produce children,
   which are then slightly mutated to keep exploring the space.
4. **Survivor selection**: from parents + children combined, keep the best half using **nondominated sorting**
   (rank by which candidates aren't dominated — beaten on every objective at once — by another) and, among
   ties, **crowding-distance sorting** (prefer the more diverse candidates) — this is what keeps the final
   output a *spread* of good solutions rather than collapsing to one.
5. Repeat until a stopping criterion (e.g. a fixed generation count).

The result is typically a **Pareto-optimal set** of mutually non-dominated counterfactuals, not one answer — a
feature, not a bug, per the diversity criterion above.

### Worked example: German Credit dataset

An SVM (RBF kernel) predicts the probability that a 58-year-old female, unskilled, in free housing, with little
savings, applying for a €6,143 loan over 48 months for a car, has good credit risk: **24.2%**. The target is
pushing that above 50%. Dandl et al.'s ten best counterfactuals (all with $o_1=0$, i.e. already crossing 50%)
consistently propose shortening the loan duration from 48 months down to as little as 23–28 months, several
propose upgrading her job from "unskilled" to "skilled," and — notably — several propose changing her recorded
sex from female to male (always paired with an age reduction of 1–30 years), which surfaces an apparent gender
bias baked into the model. None of the ten counterfactuals dominates another: some change only 2 features with
larger distance cost, others change 3–4 features but land closer to the training-data manifold — exactly the
Rashomon-effect trade-off described below, made concrete.

## The Rashomon effect

Because there are usually **many** valid counterfactuals for one instance — change income, *or* change
credit-card count and age, *or* relocate cities — Molnar calls this the **Rashomon effect** (after the film
where several witnesses tell equally plausible, contradictory stories about one event). This is workable
(diverse counterfactuals let different people pick the change that's actionable *for them*) but complicates
reporting: if an optimizer returns 23 valid counterfactuals for one instance, do you report all of them? Only
the "best" by some criterion? The tension is genuine — the multiplicity is simultaneously the source of
flexibility and the source of an unresolved reporting problem, and the book doesn't pretend there's a clean
default answer.

## Strengths

- **No extrapolation danger**: a counterfactual is just a real query to $\hat{f}$, not a fitted approximation —
  unlike [[lime]], there's no separate surrogate model whose validity radius is unclear; the interpretation is
  "as clear as it gets," with no additional assumptions or hidden machinery.
- **Two reporting options**: report the full counterfactual instance, or just the list of changed features —
  whichever suits the audience.
- **Model-access-light**: only needs the prediction function (even via a black-box web API), which suits
  companies that want to explain decisions to auditors or users without disclosing model internals or training
  data for trade-secret or data-protection reasons.
- **Works for any input→output system**, ML or not — even a hand-written rule engine, since the method never
  looks inside the box.
- **Relatively easy to implement** — fundamentally a loss function (single- or multi-objective) handed to a
  standard optimizer, modulo bookkeeping like keeping feature values in a valid range (e.g. positive apartment
  sizes).
- Directly serves **justification and recourse** — more actionable than an attribution score, and unlike
  Shapley values, a counterfactual isn't "just an estimate of something": it's a concrete, newly-created
  instance you can hand to the model and get a real prediction back for.

## Limitations

- The Rashomon effect (multiplicity) above is a genuine reporting problem, not just a strength — most people
  want one simple answer, and the real world doesn't always provide it.
- Poor for **global** model understanding — each counterfactual is a fact about one instance and one flip, an
  even more limited kind of insight than most other local methods provide (contrast [[shapley-values]]/[[shap]],
  whose per-instance attributions aggregate cleanly into global importance/dependence plots).

## Software and alternatives

Dandl et al.'s multi-objective method has a reference GitHub implementation; the Python package **Alibi**
implements both a simple Wachter-style method and an extended prototype-guided version (Van Looveren & Klaise
2021) for better interpretability and convergence. **MACE** (Karimi et al. 2020) reframes the criteria as
logical formulae and solves them with satisfiability solvers. **DiCE** (Mothilal, Sharma & Tan 2020) generates
diverse counterfactual sets via determinantal point processes, with both model-agnostic and gradient-based
variants. The **Growing Spheres** algorithm (Laugel et al. 2017) — which doesn't use the word "counterfactual"
but solves the same problem — samples points within a sphere around the instance and grows/shrinks the sphere
until a sparse counterfactual is found.

## Related

- [[anchors]] — the mirror-image local explanation: a *sufficient condition to keep* the prediction the same,
  vs. counterfactual's *minimal change to flip* it; the book explicitly calls anchors "the opposite of
  counterfactuals"
- [[interpretability]] — counterfactuals are the book's most literal implementation of the "explanations are
  contrastive" principle from Ch. 2
- [[shapley-values]] — another contrastive-vs-baseline method, but contrasting against a dataset average rather
  than a single alternative instance; explicitly *not* the same as "the prediction if this feature were removed"
- [[adversarial-examples]] — a structurally similar search (minimal input perturbation that flips a prediction),
  but adversarial examples are a security failure to guard against, while counterfactuals are the same
  mechanism repurposed as a deliberate, user-facing explanation
- [[lime]] — contrasted above on the extrapolation/surrogate-validity point
- [[fidelity]] — counterfactuals sidestep the fidelity question entirely by reporting real predictions, not an
  approximation
- [[recourse]], [[stakeholder]] — the practical goal (actionable change for a decision subject) and the audience
  this method is most often built for
- [[counterfactuals-vs-anchors]] — comparison page: counterfactuals vs anchors vs LIME
