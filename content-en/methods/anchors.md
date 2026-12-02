---
title: Scoped Rules (Anchors)
category: methods
subcategory: local-agnostic
chapter: 16
status: fleshed-out
tags: [rule-based, local-explanation, coverage, multi-armed-bandit]
updated: 2026-12-02
---


# Scoped Rules (Anchors)

Source: Ch. 16 of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch16), [original](https://christophm.github.io/interpretable-ml-book/anchors.html))

## Core idea

Anchors (Ribeiro, Singh & Guestrin 2018 — the same authors as [[lime]]) explain one prediction with an IF-THEN
rule that **"anchors"** it: as long as the rule's conditions hold, changing any *other* feature shouldn't
change the prediction. Like LIME, anchors is *perturbation-based* — it probes the model with variations of the
instance rather than inspecting internals, so it stays fully model-agnostic. But instead of LIME's continuous
linear surrogate, the explanation is a discrete, human-readable rule with an explicit **scope** — precisely
which other, possibly unseen, instances it also applies to — making it reusable in a way a per-instance linear
weight isn't. The book visualizes this difference directly: given the same perturbation space, LIME draws
whatever linear boundary best fits locally with no signal of how trustworthy that boundary is, while anchors
constructs a region whose boundary is *adapted to the model's actual behavior* and stated explicitly — anchors
are "faithful by design," LIME is faithful by hope.

**Worked example (Titanic survival)**: for a 20-year-old female, first-class passenger with a $300 ticket
(actual outcome: survived), anchors might return:

> IF `Sex = female` AND `Class = first` THEN PREDICT `Survived = true` WITH PRECISION 97% AND COVERAGE 15%

This tells you which attributes the model actually leaned on (sex and class), how trustworthy the rule is
(97% of matching neighbors get the same prediction), and how broadly it applies (15% of the perturbation
space).

## Mechanics

An anchor $A$ is a set of feature predicates. Formally, for a precision threshold $\tau$:

$$
\mathbb{E}_{\mathcal{D}_\mathbf{x}(\mathbf{z}|A)}\big[\mathbb{1}_{\hat{f}(\mathbf{x})=\hat{f}(\mathbf{z})}\big] \geq \tau,\quad A(\mathbf{x})=1
$$

In words: given instance $\mathbf{x}$, find a rule $A$ that applies to $\mathbf{x}$ ($A(\mathbf{x})=1$) such
that, among neighbors $\mathbf{z}$ drawn from the perturbation distribution *conditional on also satisfying
$A$*, at least a $\tau$ fraction get the same prediction as $\mathbf{x}$ does.

**Why exact evaluation is infeasible, and the probabilistic fix.** Evaluating the expectation above exactly
would require checking every neighbor $\mathbf{z}$ satisfying $A$ — infeasible in continuous or large input
spaces. Anchors instead uses a **probabilistic relaxation** with confidence parameter $\delta$:

$$
\mathbb{P}(prec(A) \geq \tau) \geq 1-\delta, \qquad prec(A) = \mathbb{E}_{\mathcal{D}_\mathbf{x}(\mathbf{z}|A)}\big[\mathbb{1}_{\hat{f}(\mathbf{x})=\hat{f}(\mathbf{z})}\big]
$$

samples are drawn until there's statistical confidence $1-\delta$ that the precision estimate clears $\tau$.

**Coverage** is then defined as the anchor's probability of applying at all, over the whole perturbation
distribution: $cov(A) = \mathbb{E}_{\mathcal{D}(\mathbf{x})}[A(\mathbf{z})]$. Combining precision and coverage
gives the anchor's actual optimization target — **among all rules clearing the precision bar, find the one
with maximum coverage**:

$$
\underset{A \text{ s.t. } \mathbb{P}(prec(A)\geq\tau)\geq 1-\delta}{\arg\max}\; cov(A)
$$

More predicates in a rule → higher precision but lower coverage (a rule that pins every feature to $\mathbf{x}$'s
exact values trivially reaches precision 1, but its "neighbors" are just copies of $\mathbf{x}$, so it covers
almost nothing) — an explicit **precision/coverage trade-off** that must be tuned by hand via $\tau$.

### The search: four components assembled into a beam search

1. **Candidate generation** — round 1 creates one candidate rule per feature (a single predicate each); every
   later round extends each surviving candidate by one additional, not-yet-used predicate.
2. **Best-candidate identification** — a pure-exploration **multi-armed bandit** (KL-LUCB, Kaufmann &
   Kalyanakrishnan 2013) treats each candidate rule as a slot-machine "arm": pulling an arm means sampling more
   perturbations matching that rule and observing whether the model's prediction matches $\mathbf{x}$'s. The
   bandit adaptively decides which candidates deserve more samples, minimizing total model calls while still
   converging on accurate precision estimates. This reinforcement-learning flavor — sequential,
   budget-aware exploration rather than one-shot regression — is what structurally distinguishes anchors from
   LIME's simpler weighted-regression fit.
3. **Candidate precision validation** — draws additional samples for any candidate whose precision estimate
   isn't yet statistically confident enough relative to $\tau$.
4. **Modified beam search** — a breadth-first variant that carries the $B$ best candidates ($B$ = beam width)
   from each round into the next, generating longer rules from them. Since each feature can enter a rule at
   most once, the search runs at most $p$ rounds (one per feature). A larger $B$ makes the search less likely to
   get stuck in a local optimum, at the cost of more model calls.

### Complexity

With beam width $B$ and $p$ features, runtime is:

$$
\mathcal{O}(B \cdot p^2 + p^2 \cdot \mathcal{O}_{\text{MAB}[B\cdot p,\, B]})
$$

— because the bandit must repeatedly extract the top $B$ candidates out of $B\cdot p$ at each of $p$ rounds, the
$p^2$ term dominates most bandit implementations' contribution to runtime. In short: efficiency degrades as the
feature count grows.

### Worked example: bike rental classification

Turning the bike-rental regression into a binary "above/below trend" classification task, a random forest is
explained with anchors built from an intuitive default perturbation space: sample from the training data,
keeping the instance's fixed (anchor) predicate values and swapping in another randomly-sampled instance's
values for everything else. With $\tau=0.9$, most confidently-classified instances get short, high-coverage
anchors dominated by temperature (the model's biggest lever); instances sitting closer to a decision boundary
get longer, lower-coverage anchors involving more features — a rule's length is itself a diagnostic signal for
how close an instance sits to a decision boundary. Numeric features need **discretization** first (binning
continuous ranges into intervals) so that predicates like "temperature > 20°C" are expressible at all; too
little discretization yields overly specific, low-coverage rules, while overly coarse discretization can blur a
real decision boundary.

**A caveat on the default perturbation space**: sampling from the training set inherits any class imbalance in
it, skewing which rules get found and how precision is estimated. Fixes include a custom (e.g. balanced or
normal) sampling distribution — at the cost of neighbors no longer being representative, which changes what
"coverage" even means — or tightening the bandit's $\delta$/$\epsilon$ so it draws enough extra samples that
minority-class neighbors show up in adequate absolute numbers.

## Strengths

- **Rules are easy to interpret even for laypeople**, and unlike LIME, come with a stated validity scope
  (coverage) rather than an implicit, uncertain neighborhood.
- **Subsettable and self-quantifying**: coverage doubles as an importance measure — high-coverage anchors
  describe more of the model's behavior.
- **Faithful by design**: because the precision guarantee is baked into the search objective itself, anchors
  don't suffer LIME's silent-extrapolation problem.
- **Works for non-linear or locally complex decision boundaries** — because it uses reinforcement-learning-style
  search rather than fitting a surrogate, it's less prone to underfitting a genuinely non-linear local boundary.
- **Model-agnostic**, applicable to any classifier.
- **Shows robustness (or its absence)** directly, since the rule states exactly what can vary freely without
  changing the outcome.
- **Parallelizable**: bandits that support batch sampling (e.g. BatchSAR) let the search scale efficiently.

## Limitations

- **Highly configurable, with real trade-offs to tune by hand** — beam width, precision threshold $\tau$, MAB
  confidence $\delta$, and the perturbation function itself all need domain-specific tuning; there's no
  one-size-fits-all default outside tabular data.
- **Requires discretizing numeric features** and a domain-specific perturbation function — straightforward for
  tabular data, but the book notes plainly that the concept doesn't transfer to some domains at all (e.g. images
  have no natural analogue of "coverage" across superpixels the way tabular features do).
- **Many model calls required**, like all perturbation-based explainers; despite the bandit's efficiency gains,
  runtime still depends heavily on how expensive the underlying model is to query, and scales roughly
  quadratically in the number of features.
- **Inherits any class imbalance** in the default (training-data) perturbation space, biasing which rules get
  found.
- **Coverage is undefined in some domains** — there's no obvious universal definition of how one image's
  superpixels compare in "coverage" to another's.

## Anchors vs. LIME, and vs. Counterfactuals

Same lineage as [[lime]] (Ribeiro et al.), but a different explanation *shape*: LIME returns continuous
per-feature weights from a linear surrogate; anchors returns a discrete, scoped rule from a search/bandit
procedure. Anchors is also a natural counterpoint to [[counterfactual-explanations]]: an anchor states a
**sufficient condition for the prediction to stay the same** (what can vary freely without changing the
outcome), while a counterfactual states the **minimal change needed to flip the outcome** — two mirror-image,
rule-like/contrastive ways of scoping a local explanation around an instance. The book explicitly frames
anchors as "the opposite of counterfactuals" in this sense.

## Software

Two implementations exist: the original authors' Python `anchor` package (also integrated into **Alibi**), and
a Java implementation with an R interface (`anchors` package) used for the tabular examples above. As of the
book's writing, tooling supports tabular data only, though the method is theoretically extensible to other
domains with a suitable perturbation function.

## Related

- [[lime]] — predecessor method, same research group, rules vs. linear surrogate
- [[counterfactual-explanations]] — the flip-side framing (sufficient condition to keep vs. minimal change to
  alter the prediction)
- [[interpretability]] — anchors' rule format directly matches the "selective, contrastive, general" criteria
  for human-friendly explanations from Ch. 2
- [[decision-rules]] — the interpretable-model counterpart: anchors produces IF-THEN rules as a post-hoc local
  explanation, where decision-rule models are trained as inherently rule-based predictors from the start
- [[fidelity]] — anchors' precision guarantee is a formalized, statistically-tested version of local fidelity
- [[counterfactuals-vs-anchors]] — comparison page: anchors vs counterfactuals vs LIME
