---
title: SHAP
category: methods
subcategory: local-agnostic
chapter: 18
status: fleshed-out
tags: [game-theory, feature-attribution, additivity-axiom, additive-feature-attribution, global-aggregation]
updated: 2026-12-02
---


# SHAP (SHapley Additive exPlanations)

Source: Ch. 18 of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch18), [original](https://christophm.github.io/interpretable-ml-book/shap.html))

## Core idea

SHAP (Lundberg & Lee 2017) is not a different quantity from [[shapley-values]] — it's a specific *estimation
and presentation framework* for them: faster algorithms for computing Shapley values (especially for tree
ensembles), an explicit reframing as an **additive feature attribution model** that mathematically connects
Shapley values to [[lime]], and a whole ecosystem of global plots built by aggregating per-instance Shapley
values. Read [[shapley-values]] first — this page is "Shapley values 2.0," not a separate theory. Historically,
Shapley values for ML predictions existed years earlier (Štrumbelj & Kononenko 2011/2014) but never caught on;
SHAP's real contribution was popularizing them via faster computation and a unifying theoretical story, not a
new mathematical object.

## The additive-attribution framing (the LIME bridge)

SHAP writes any attribution method — including LIME — in one common form:

$$
g(\mathbf{z}') = \phi_0 + \sum_{j=1}^M \phi_j z_j'
$$

Here $\mathbf{z}'\in\{0,1\}^M$ is a "coalition vector" — the book's "simplified features" — where a 1 means a
feature (or, for images, a superpixel; for text, a word) is "present" and 0 means "absent," and a mapping
function $h_\mathbf{x}$ converts a coalition vector back into a real, predictable instance (for tabular data:
1's take $\mathbf{x}$'s own values, 0's take a randomly-sampled donor instance's values — exactly the
marginalization trick from [[shapley-values]]). When every feature is present ($\mathbf{z}'=\mathbf{1}$), the
formula collapses to $\hat{f}(\mathbf{x}) = \phi_0 + \sum_j \phi_j$ — the Shapley Efficiency axiom under a new
name, **local accuracy**, with $\phi_0 = \mathbb{E}[\hat{f}(X)]$.

SHAP names three properties instead of Shapley's four:

1. **Local accuracy** — as above, Efficiency renamed.
2. **Missingness** — $z_j'=0 \Rightarrow \phi_j=0$: a feature marked absent in the coalition gets zero
   attribution. Lundberg himself calls this a "minor book-keeping property" rather than a deep one — without it
   a missing feature could in principle carry an arbitrary $\phi_j$ without violating local accuracy (since it's
   multiplied by $z_j'=0$ anyway); in practice it mainly matters for constant features.
3. **Consistency** — if a model changes so that a feature's marginal contribution never decreases (holding
   everything else fixed), that feature's attribution can't decrease either. Lundberg & Lee show Consistency
   *implies* Symmetry, Dummy, and Linearity/Additivity — so SHAP's three named properties are logically
   equivalent to Shapley's four, just packaged differently.

**The crucial insight, spelled out**: LIME uses this exact same linear-model form for $g$, but weights perturbed
samples by a proximity kernel measuring closeness to $\mathbf{x}$ in feature space. SHAP instead derives a
specific weighting — the **SHAP kernel** — chosen so that the weighted-linear-regression coefficients are
*provably equal to the true Shapley values*. Swap LIME's proximity weighting for the SHAP kernel inside LIME's
own fitting procedure, and LIME computes Shapley values exactly. This is the concrete mechanism behind "SHAP
unifies LIME and Shapley values" — not a loose analogy, but one specific kernel substitution.

## SHAP estimation methods, three ways

### KernelSHAP

Historically central (it's what originally motivated the whole paper and the LIME connection), but the `shap`
package no longer defaults to it because it's slow — still worth understanding since it makes the Shapley/LIME
connection concrete.

**Five steps:**

1. Sample coalition vectors $\mathbf{z}_k' \in \{0,1\}^M$ for $k=1,\ldots,K$ (e.g., by repeated coin flips per
   entry).
2. Map each coalition to a real, predictable instance via $h_\mathbf{x}(\mathbf{z}_k')$ and get
   $\hat{f}(h_\mathbf{x}(\mathbf{z}_k'))$ — for tabular data, $h_\mathbf{x}$ fills 0-entries with a randomly
   sampled donor instance's values, so $\hat f(h_\mathbf x(\mathbf z'))=\mathbb E_{X_{-j}}[\hat f(x_j,X_{-j})]$,
   the same marginal-distribution integration as plain Shapley values (and inheriting the same
   unrealistic-combination risk when features are correlated).
3. Weight each coalition with the **SHAP kernel**:
   $$\pi_\mathbf{x}(\mathbf{z}') = \frac{M-1}{\binom{M}{|\mathbf{z}'|}\,|\mathbf{z}'|\,(M-|\mathbf{z}'|)}$$
   where $|\mathbf{z}'|$ is the number of present features in that coalition. This kernel gives the **largest**
   weight to the **smallest and largest** coalitions (a coalition of one feature isolates that feature's main
   effect; a coalition of all-but-one reveals that feature's total effect including interactions) and the
   **smallest** weight to mid-sized coalitions (least informative about any one feature, since there are so many
   of them). Because the extreme coalitions carry most of the weight, an efficient implementation spends budget
   $2M$ up front on all size-1 and size-($M$−1) coalitions before sampling the rest.
4. Fit a **weighted linear regression** minimizing
   $L(\hat f,g,\pi_\mathbf{x}) = \sum_{\mathbf{z}'} [\hat f(h_\mathbf{x}(\mathbf{z}')) - g(\mathbf{z}')]^2\,
   \pi_\mathbf{x}(\mathbf{z}')$ — ordinary weighted least squares.
5. The fitted coefficients $\phi_j$ **are** the Shapley values (Lundberg & Lee prove this kernel choice makes
   weighted-LS recover them exactly).

The KernelSHAP/LIME weighting contrast in one line: LIME weights samples by *proximity* (fewer changed features
= closer = higher weight, monotonically); SHAP weights by an inverted-U over coalition *size* (extremes get more
weight, the middle gets less) — a fundamentally different design driven by a fairness proof rather than a
locality intuition. An L1 penalty can be added to the loss for sparser explanations, though the book notes it's
unclear whether the result remains a "valid" Shapley value once regularized.

### TreeSHAP

Lundberg, Erion & Lee (2019) — a model-specific estimator restricted to tree-based models (decision trees,
random forests, gradient-boosted trees), trading generality for speed: $O(TLD^2)$ vs. KernelSHAP's exact
$O(TL2^M)$, where $T$ = number of trees, $L$ = max leaves per tree, $D$ = max tree depth. This complexity win —
turning an exponential-in-$M$ problem into one that's polynomial in tree shape — is credited as a major reason
Shapley-value-based explanation went mainstream at all.

**Two variants, and why they differ:**

- **Interventional TreeSHAP** computes the *classic* (true) Shapley values. The key efficiency trick: a decision
  tree only has as many distinct predictions as it has leaves (a depth-5 binary tree has at most 32), so most of
  the exponentially many coalitions would produce the *same* prediction anyway — interventional TreeSHAP walks
  tree paths directly, computing only the marginal contributions that could actually change a leaf reached,
  instead of enumerating all coalitions explicitly. For a single background point $\mathbf{z}$ and single tree,
  it recursively combines path-weighted contributions; for an ensemble, combine per-tree Shapley values the same
  way the ensemble combines predictions (e.g. average, for a random forest) — this is exactly the Additivity
  axiom from [[shapley-values]] doing the work.
- **Path-dependent TreeSHAP** pushes *all* coalition subsets down the tree simultaneously, tracking at each split
  how many training instances fall into each subset — a conditional-expectation-flavored computation rather than
  a marginal one. This was the `shap` package's original default; the package now defaults to interventional
  instead.

The book is candid that the full internals of both variants are intricate enough that even the author
describes giving only "the rough idea" rather than a complete derivation — a genuinely compressed part of the
chapter worth flagging as a place to go to the original paper for full rigor.

**Why the distinction matters in practice**: path-dependent TreeSHAP's conditional-like behavior means a feature
*uninvolved* in the prediction can still receive a nonzero attribution if it's correlated with an involved
feature (Sundararajan & Najmi 2020; Janzing, Minorics & Blöbaum 2020) — because conditioning on a correlated
feature silently changes the value function itself, which is a different game than the one classic Shapley
values solve. This is the same marginal-vs-conditional tension flagged on [[shapley-values]], now made concrete
in a specific fast estimator.

### Permutation method

The most efficient **model-agnostic** estimator (works for any model, not just trees). Worked through with the
apartment's four features $x_\text{park}, x_\text{cat}, x_\text{area}, x_\text{floor}$: draw a random
permutation, e.g. $(x_\text{cat}, x_\text{area}, x_\text{park}, x_\text{floor})$, and build up coalitions
left-to-right — add $x_\text{cat}$ to $\emptyset$, then $x_\text{area}$ to $\{x_\text{cat}\}$, then
$x_\text{park}$ to $\{x_\text{cat},x_\text{area}\}$, then $x_\text{floor}$ to the triple — while *simultaneously*
walking the same permutation right-to-left (add $x_\text{floor}$ to $\emptyset$, then $x_\text{park}$, then
$x_\text{area}$, then $x_\text{cat}$). This **antithetic sampling** (forward + backward) is efficient because
consecutive coalitions share most of their members — the prediction for $\{x_\text{cat},x_\text{area}\}$ is
reused both to compute $x_\text{park}$'s marginal contribution (added next) and $x_\text{area}$'s (added
previous step) — so each new feature added costs only one new model call, not a fresh coalition evaluation from
scratch. Formally, with $o(k)$ the $k$-th sampled permutation:

$$
\hat\phi_j^{(i)} = \frac{1}{2m}\sum_{k=1}^m \big(\hat\Delta_{o(k),j} + \hat\Delta_{-o(k),j}\big)
$$

— average the forward-permutation and backward-permutation marginal contributions for feature $j$ across $m$
sampled permutations. This method **always exactly satisfies the Efficiency axiom** by construction (the SHAP
values from one permutation already sum to the full prediction gap), and per Mitchell et al. (2022) it performs
very well relative to other sampling estimators. The `shap` package defaults to about 10 permutations.

## Worked example: penguin sex classification

A 100-tree random forest predicting penguin sex, explained with fast interventional TreeSHAP using the marginal
(not conditional) distribution — so the interpretation matches plain Shapley values exactly, just computed
faster. The package visualizes attributions as **force plots**: each feature is an arrow pushing the prediction
up (positive Shapley value) or down (negative) from a baseline (the average prediction across all instances, in
this case 0.47), with all the forces balancing exactly at the instance's actual predicted value. One example
penguin gets a high P(Adelie) driven mainly by a small bill length; another gets a low P(Adelie) driven by both
large bill length and large flipper length.

## Global aggregation — SHAP's real differentiator over plain Shapley values

Stacking per-instance Shapley values into an $n\times p$ matrix (one row per instance, one column per feature)
unlocks a suite of global views built from the *same atomic unit* as the local explanations — this shared
foundation is what the chapter frames as SHAP's biggest practical advantage over stitching together unrelated
local (LIME) and global (PDP, permutation importance) methods:

- **SHAP feature importance** — average the *absolute* Shapley value per feature across all instances:
  $I_j = \frac{1}{n}\sum_i |\phi_j^{(i)}|$. In the penguin example, body mass tops the ranking, moving predicted
  probability by about 0.25 on average. An alternative to [[permutation-feature-importance]] with a genuinely
  different definition of "important": magnitude of attribution vs. loss increase from shuffling.
- **Summary plot** — one point per (instance, feature) pair: y-axis is the feature (ranked by importance),
  x-axis is the Shapley value, color encodes the feature's raw value (low→high), with overlapping points
  jittered vertically to show density. This single chart layers importance ranking, direction of effect, and
  spread all at once — e.g. showing that higher body mass pushes P(female) down, and that body mass also has
  the widest range of effects across penguins.
- **Dependence plot** — plot $\{(x_j^{(i)}, \phi_j^{(i)})\}_{i=1}^n$ for one feature $j$: feature value on the
  x-axis, that instance's Shapley value on the y-axis. An alternative to
  [[partial-dependence-plot]]/[[accumulated-local-effects]] that additionally shows *variance* at each x
  position — dispersion at a given feature value signals an interaction with some other feature, information
  PDP/ALE's mean-only curves can't show. The dependence plot can be automatically colored by whichever other
  feature interacts most strongly (see interaction values below).
- **SHAP interaction values** — a pairwise Shapley-style interaction index that isolates the *pure* interaction
  effect between features $i$ and $j$, after subtracting out their individual main effects:
  $$\phi_{i,j} = \sum_{S \subseteq \setminus\{i,j\}} \frac{|S|!(M-|S|-2)!}{2(M-1)!}\,\delta_{ij}(S), \qquad
  \delta_{ij}(S) = \hat f_\mathbf{x}(S\cup\{i,j\}) - \hat f_\mathbf{x}(S\cup\{i\}) - \hat f_\mathbf{x}(S\cup\{j\}) + \hat f_\mathbf{x}(S)$$
  — averaged over coalitions the same way ordinary Shapley values are. Computing this for every feature pair
  yields one $M\times M$ interaction matrix per instance. In the penguin example, coloring the bill-length
  dependence plot by body mass (the strongest detected interaction) shows that for longer bills, bill length's
  contribution to P(Adelie) diverges depending on body mass. For deeper interaction analysis, the book points to
  the dedicated `shapiq` package (Muschalik et al. 2024).
- **Clustering by explanation similarity** — because every Shapley value lives on the same prediction-scale
  unit (unlike raw features, which might mix meters, percentages, and sensor units with no common scale),
  instances can be clustered directly on their Shapley-value vectors using any standard clustering method (e.g.
  hierarchical agglomerative clustering), grouping instances by *why* the model predicted what it did rather
  than by superficial feature similarity. The book visualizes this as many force plots rotated vertically and
  ordered by clustering similarity, side by side.

## Strengths

- Inherits all Shapley guarantees: **solid theory, fair distribution, contrastive explanations**.
- **Fast for tree ensembles** — arguably the single biggest reason Shapley-value-based explanation became
  mainstream, since slow computation was historically the main adoption barrier.
- **Connects LIME and Shapley values** into one theoretical picture, helping unify the interpretable-ML field
  rather than leaving it as a pile of unrelated heuristics.
- **One atomic unit for local and global interpretation**: unlike combining LIME (local) with PDP/permutation
  importance (global) from unrelated foundations, SHAP's local attributions and global summaries are
  mathematically consistent with each other by construction.

## Limitations

- **KernelSHAP is slow** — impractical at scale, and all the global aggregation plots need Shapley values
  computed for *many* instances, compounding the cost.
- **KernelSHAP (and marginal-distribution TreeSHAP) ignores feature dependence** — the same correlated-feature
  problem as [[shapley-values]]/[[permutation-feature-importance]]: sampling replacement values from the
  marginal distribution over-weights unlikely combined instances.
- **Path-dependent TreeSHAP can give unintuitive nonzero attributions** to features with no real causal role in
  the prediction, because it silently swaps in a conditional-expectation value function.
- Inherits **all of Shapley values' misinterpretation risks** (not a sensitivity measure, not "prediction if
  removed," always relative to a reference dataset).
- **Deliberately gameable**: Slack et al. (2020) show SHAP explanations can be constructed to mask a biased
  model — not a problem for the data scientist producing the explanation (arguably an advantage if they're
  acting in bad faith), but a real concern for anyone *receiving* a SHAP explanation and trying to trust it, the
  same critique leveled at [[lime]].

## Software

Lundberg's `shap` Python package (now maintained by a larger team) is the reference implementation, integrated
directly into `xgboost`, `LightGBM`, and the general-purpose `PiML` toolbox; R has `shapper` and `fastshap`, plus
built-in SHAP support in the R `xgboost` package. Pairwise interaction analysis specifically has its own
package, `shapiq`.

## Related

- [[shapley-values]] — the underlying theory; SHAP is a specific estimation/presentation layer on top, not a
  competing method — the most important link in this cluster, read bidirectionally
- [[coalition]] — the coalition-vector vocabulary SHAP's additive-attribution framing is built on
- [[lime]] — same additive-attribution mathematical form, unified via the SHAP kernel argument above
- [[partial-dependence-plot]], [[accumulated-local-effects]] — alternatives to SHAP dependence plots at the
  global level
- [[permutation-feature-importance]] — a rival global importance measure with a different definition of
  "important" (loss-increase vs. attribution-magnitude)
- [[shapley-axioms]] — the four properties SHAP inherits and renames (Efficiency → "local accuracy")
- [[feature-interaction]] — the book's dedicated treatment of interaction detection, which SHAP interaction
  values give a Shapley-consistent, per-instance-decomposable alternative to
- [[saliency-maps]], [[detecting-concepts]] — the neural-network-specific side of feature/concept attribution;
  SHAP itself is model-agnostic and applies to networks too, but these chapters use gradient- or concept-based
  mechanisms instead
- [[interpretability]], [[fidelity]] — the contrastive-explanation and truthfulness lenses this whole cluster
  is built on
- [[lime-vs-shap]] — side-by-side comparison with LIME
- [[feature-importance-methods]] — SHAP importance vs permutation and LOFO importance
