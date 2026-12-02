---
title: Shapley Values
category: methods
subcategory: local-agnostic
chapter: 17
status: fleshed-out
tags: [game-theory, feature-attribution, coalition, additivity-axiom, contrastive-explanation]
updated: 2026-12-02
---


# Shapley Values

Source: Ch. 17 of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch17), [original](https://christophm.github.io/interpretable-ml-book/shapley.html))

## Core idea

Treat a prediction as a cooperative game: the feature *values* of one instance are "players," and the "payout"
is the gap between the actual prediction and the average prediction over a reference dataset. The Shapley
value (Shapley 1953; brought to ML by Štrumbelj & Kononenko 2011/2014) tells you how to split that payout
*fairly* across the players. This is a **contrastive explanation** in the sense of [[interpretability]] (Ch.
2) — it literally answers "why this prediction instead of the average one" — but contrasts against a
*dataset's average*, not a single alternative instance the way [[counterfactual-explanations]] does.

### Worked example: the apartment (walked through in full)

A model predicts €300,000 for a specific apartment (50 m², 2nd floor, park nearby, cats banned); the average
prediction across all apartments is €310,000. The gap to explain is **−€10,000**. Treating `park-nearby`,
`area-50`, `floor-2nd`, and `cat-banned` as four players, one valid Shapley attribution is:

| feature | contribution |
|---|---|
| `park-nearby` | +€30,000 |
| `area-50` | +€10,000 |
| `floor-2nd` | €0 |
| `cat-banned` | −€50,000 |

These sum to exactly −€10,000 — the actual minus the average prediction. This exactness is not a coincidence;
it's the **Efficiency** axiom below, enforced by construction.

### How one contribution is actually computed

To estimate `cat-banned`'s marginal contribution *when added to* the coalition `{park-nearby, area-50}`: since
that coalition excludes `floor-2nd`, simulate "floor is absent" by sampling a **donor** apartment at random from
the data and borrowing its floor value (say, `floor-1st`). Predict the price for `{park-nearby, area-50,
floor-1st(donor), cat-banned}` — say €310,000. Now remove `cat-banned` from the coalition too, borrowing the
donor's cat-policy value as well (say `cat-allowed`, though it could have come out `cat-banned` again by chance)
and predict again — say €320,000. The marginal contribution of `cat-banned` in this one sampled repetition is
€310,000 − €320,000 = **−€10,000**. This estimate depends entirely on which donor got drawn, so it must be
repeated many times and averaged for a stable estimate.

### Every coalition matters, not just one

The estimate above used one specific coalition (`{park-nearby, area-50}`) as the base to add `cat-banned` to.
The *exact* Shapley value needs the marginal contribution of `cat-banned` averaged over **every possible
coalition of the other three features**, i.e. all 8 subsets of `{park-nearby, area-50, floor-2nd}`: the empty
set, each single feature alone, each pair, and the full triple. For each of these 8 coalitions, compute the
prediction with and without `cat-banned` added, take the difference, and combine all 8 differences into a
weighted average (weighted so that every possible *order* in which features could join a coalition is counted
equally — see the formula below). Repeating this whole procedure for `park-nearby`, `area-50`, and `floor-2nd`
in turn recovers the full attribution table above, guaranteed to sum to the observed gap.

## Mechanics

$$
\phi_j(val)=\sum_{S\subseteq\{1,\ldots,p\} \setminus \{j\}}\frac{|S|!\left(p-|S|-1\right)!}{p!}\left(val\left(S\cup\{j\}\right)-val(S)\right)
$$

Reading this term by term: $S$ ranges over every subset of the features **other than** $j$; $val(S)$ is the
model's prediction using only the features in $S$ (with the rest marginalized out), minus the average
prediction; $val(S\cup\{j\}) - val(S)$ is $j$'s **marginal contribution** to that specific coalition; and the
fraction $\frac{|S|!(p-|S|-1)!}{p!}$ is a combinatorial weight that amounts to averaging over every possible
*ordering* in which the $p$ features could arrive one at a time (there are $p!$ orderings total; for a fixed
$S$ of size $|S|$, there are $|S|!$ ways to order the features that arrive before $j$ and $(p-|S|-1)!$ ways to
order those that arrive after, hence that specific weight). An intuitive restating from the book: imagine
feature values entering a room one at a time in random order; the Shapley value of a feature is the *average*
change in prediction the coalition already in the room experiences when that feature joins.

$val_{\mathbf{x}}(S)$ itself is defined via marginalization over the excluded features $X_C$ (with
$S \cup C = \{1,\ldots,p\}$):

$$
val_{\mathbf{x}}(S) = \int \hat{f}(x_1,\ldots,x_p)\,d\mathbb{P}_{X_C} - \mathbb{E}[\hat{f}(\mathbf{X})]
$$

— i.e., predict with the features in $S$ fixed at $\mathbf{x}$'s values and the rest integrated out over their
marginal distribution (in practice: replaced with values sampled from a reference dataset), then subtract the
overall average prediction.

**Connection to linear models.** For a linear model $\hat{f}(\mathbf{x}) = \beta_0 + \sum_j \beta_j x_j$, the
"Shapley-style" contribution of feature $j$ has a closed form: $\phi_j = \beta_j x_j - \beta_j\mathbb{E}[X_j]$
— feature effect minus its average effect. Summing these across all $p$ features telescopes exactly to
$\hat{f}(\mathbf{x}) - \mathbb{E}[\hat{f}(\mathbf{X})]$, the same efficiency property Shapley values generalize
to *any* model, not just linear ones.

## The four axioms

Shapley values are the **only** attribution method satisfying all four properties together — this joint
uniqueness is the entire basis of their "fair payout" claim (fully detailed on [[shapley-axioms]]):

- **Efficiency** — contributions sum exactly to (prediction − average): $\sum_j \phi_j = \hat{f}(\mathbf{x}) -
  \mathbb{E}[\hat{f}(\mathbf{X})]$.
- **Symmetry** — if two features $j,k$ contribute identically to every possible coalition
  ($val(S\cup\{j\})=val(S\cup\{k\})$ for all $S$ excluding both), they get equal attributions.
- **Dummy** — a feature that never changes the prediction, in any coalition, gets attribution exactly 0.
- **Additivity** — for a game with combined payout $val + val^+$, the Shapley values add: $\phi_j + \phi_j^+$.
  Concretely: for a random forest (an average of many trees' predictions), you can compute each tree's Shapley
  values separately and average them to get the forest's Shapley values — no need to treat the ensemble as one
  opaque unit.

## Estimation

Exact computation needs all $2^p$ coalitions per feature — infeasible beyond a handful of features. Štrumbelj &
Kononenko (2014)'s Monte Carlo fix, spelled out as an algorithm:

**To estimate $\phi_j$ for one feature, over $M$ iterations:**

1. Draw a random "donor" instance $\mathbf{z}$ from the reference data.
2. Draw a random permutation (ordering) $\mathbf{o}$ of all $p$ features.
3. Build two near-identical vectors that agree on everything except whether feature $j$ is drawn from
   $\mathbf{x}$ or from $\mathbf{z}$: for features ordered *before* $j$, both vectors take values from
   $\mathbf{x}$; for features ordered *after* $j$, both take values from $\mathbf{z}$; at position $j$ itself,
   one vector ($\mathbf{x}_{+j}$) takes $\mathbf{x}$'s value, the other ($\mathbf{x}_{-j}$) takes $\mathbf{z}$'s.
   (The feature order is only a device for deciding which side of $j$ each feature falls on — features stay at
   their normal vector positions when actually passed to the model. The book calls the resulting hybrid vector a
   "Frankenstein's Monster" assembled from two real instances.)
4. Compute $\phi_j^{(m)} = \hat{f}(\mathbf{x}_{+j}) - \hat{f}(\mathbf{x}_{-j})$.

Average $\phi_j^{(m)}$ over all $M$ iterations: $\hat\phi_j(\mathbf{x}) = \frac{1}{M}\sum_{m=1}^M \phi_j^{(m)}$.
This has to be repeated separately for every feature to get the full attribution vector. Cost still scales with
both the number of features and the required sample count $M$ — with no clean rule of thumb for choosing $M$
(more samples reduce variance but cost more compute); see [[shap]] for faster, model-specific estimators that
supersede this generic Monte Carlo approach in practice.

## More worked examples from the book

- **Penguin sex classification** (random forest): a male penguin gets predicted P(female)=0.21, which is −0.31
  below the average P(female)=0.51 (rounding note aside, contributions sum to the gap). Bill length contributes
  *positively* toward "female" even though most other features correctly point toward "male" — a case where one
  feature's local contribution runs counter to the overall prediction. Restricting the reference dataset to only
  same-species (Adelie) penguins changes the story: now body weight becomes the dominant reason for a low
  P(female) — a direct illustration that **Shapley-value interpretation is always relative to whichever
  reference dataset supplied the "absent" players' values**, and switching that reference can switch the
  headline explanation.
- **Bike rentals** (random forest): a predicted 5,028 rentals sits 505 above the average of 4,522; temperature
  and humidity are the largest positive contributors, while low rental counts two days prior is the largest
  negative contributor — again summing exactly to +505.

## Strengths

- **Solid theory** — the only method with an axiomatic fairness guarantee (Efficiency, Symmetry, Dummy,
  Additivity together).
- **Full, fairly-distributed explanation** using all features (contrast [[lime]], which gives no such
  distribution guarantee and prefers sparse, partial explanations).
- Supports **contrastive explanations** against any reference subset or single data point, not just the
  dataset average — the penguin-species example above shows this in practice.

## Limitations

- **Expensive**: exact computation is exponential in the number of features; Monte Carlo approximation trades
  variance for speed, with no clean rule of thumb (e.g. a Chernoff-bound-style guarantee) for how large $M$
  needs to be.
- **Easy to misinterpret**: a Shapley value is *not* "the prediction change if this feature were removed from
  training" — it's an average marginal contribution across coalitions. Per Bilodeau et al. (2024), it's also
  *not* a local-sensitivity/gradient-style quantity: a positive Shapley value does **not** mean increasing the
  feature would increase the prediction. Pair with [[ceteris-paribus]] or [[individual-conditional-expectation]]
  for the sensitivity view Shapley values don't give.
- **Not sparse** — uses every feature, unlike LIME's selective explanations; a poor fit when a short explanation
  is the actual goal (SHAP's regularized variants partly address this — see [[shap]]).
- **No predictive surrogate**: unlike LIME, Shapley values can't answer "if I changed X, what would happen,"
  only "how did the observed X contribute to this one prediction."
- **Correlated features** cause the same marginalization problem as [[partial-dependence-plot]]/
  [[permutation-feature-importance]]: sampling replacement values from the marginal distribution creates
  unrealistic combined instances. One partial fix is permuting correlated features together as a single unit to
  get one joint Shapley value; switching to conditional sampling instead fixes realism but breaks the Symmetry
  axiom (Sundararajan & Najmi 2020; further discussed by Janzing, Minorics & Blöbaum 2020) — an unavoidable
  trade-off, not a bug to be patched away.

## Software and alternatives

Implemented in R's `iml` and `fastshap` packages, and in Julia's `Shapley.jl`. A related but distinct method,
**BreakDown** (Staniak & Biecek 2018, R package `breakDown`), builds up the same kind of attribution
step-by-step instead of over all coalitions — start from an empty "team," greedily add whichever feature value
contributes most at each step, and stop once all are added. It's faster than exact Shapley computation and
gives identical results when the model has no feature interactions, but a feature's credited contribution then
depends on which features already happen to be in the team when it joins — the chief drawback compared to
Shapley's coalition-averaged fairness.

## Related

- [[shap]] — **the** modern way to estimate and present Shapley values (fast tree-specific estimators, an
  additive-model framing that connects to LIME, and a suite of global aggregation plots); read together, this
  is the single most important link in this cluster
- [[coalition]] — the game-theory vocabulary this whole method is built on, expanded on its own page
- [[lime]] — rival additive attribution method, contrasted above on theory and sparsity
- [[counterfactual-explanations]] — contrastive-vs-a-single-instance sibling to this contrastive-vs-average
  method; explicitly *not* the same as "the prediction if this feature were removed"
- [[shapley-axioms]] — the four properties (Efficiency, Symmetry, Dummy, Additivity) expanded on their own page
- [[detecting-concepts]], [[saliency-maps]] — neural-network-specific explanation methods that either borrow
  this chapter's attribution framing directly (TCAV) or compare against its axiomatic completeness (Integrated
  Gradients' "completeness" echoes Efficiency)
- [[influential-instances]] — a training-data-centric alternative to this feature-centric attribution: which
  *examples*, not which *features*, drove the prediction
- [[ceteris-paribus]], [[individual-conditional-expectation]] — recommended pairing for the local-sensitivity
  view Shapley values lack
- [[permutation-feature-importance]] — the same correlated-feature marginalization problem shows up there too
- [[interpretability]] — the contrastive-explanation principle this method operationalizes
- [[lime-vs-shap]] — comparison page: Shapley/SHAP attributions vs LIME
