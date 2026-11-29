---
title: Functional Decomposition
category: methods
subcategory: global-agnostic
chapter: 22
status: fleshed-out
tags: [theory, unifying-framework, functional-anova, orthogonality, main-effects, interactions]
updated: 2026-07-23
---


# Functional Decomposition

Source: Ch. 22 of the book ([raw](https://christophm.github.io/interpretable-ml-book/decomposition.html), [original](https://christophm.github.io/interpretable-ml-book/decomposition.html))

## The unifying idea

This chapter is the **theoretical umbrella beneath [[partial-dependence-plot]], [[accumulated-local-effects]],
and [[feature-interaction]]** (and beyond — [[permutation-feature-importance]], [[shapley-values]],
[[glm-gam]]s all make more sense once seen through this lens). Any prediction function
$\hat{f}: \mathbb{R}^p \to \mathbb{R}$ can, in principle, be written as a sum of components indexed by feature
subsets $S \subseteq \{1,\ldots,p\}$:

$$\hat{f}(\mathbf{x}) = \sum_{S \subseteq \{1,\ldots,p\}} \hat{f}_S(\mathbf{x}_S)$$

— an intercept ($S=\emptyset$), $p$ main effects ($|S|=1$), $\binom{p}{2}$ pairwise interactions, and so on up
to the single full $p$-way interaction term. There are $2^p$ possible components in total (e.g. 10 features
give 1,024 components: 1 intercept, 10 main effects, 90 two-way interactions, 720 three-way interactions, ...),
which is also why decomposition is only practically useful up to 2-way interactions: beyond that it's both
computationally infeasible and un-visualizable.

## Worked motivating example

Take $\hat f(x_1,x_2) = 2 + e^{x_1} - x_2 + x_1 x_2$. Reading the formula directly, you'd say: main effect of
$X_1$ is $e^{x_1}$, main effect of $X_2$ is $-x_2$, interaction is $x_1 x_2$, intercept $\approx 3.18$ (the
mean-adjustment constant that falls out of centering, not simply the "2" in the formula). This looks obviously
correct — but the book uses it to expose two problems with "just read the formula":

- **Problem 1**: real machine-learning models (random forests, neural nets) don't come with a neat closed-form
  formula to read off in the first place — you need a *method* that works from only the prediction function.
- **Problem 2**, the deeper one: what counts as "interaction" isn't obvious even with a clean formula. Take
  $\hat f(x_1,x_2)=x_1\cdot x_2$ with both features independent and positive. Naively "reading the formula"
  says this is pure interaction with zero main effects. But fix $x_2=1$: the function is just $x_1$ — increasing
  $x_1$ increases the prediction, *regardless* of what $x_2$ is. That's a genuine main effect of $X_1$, not
  nothing. So a multiplicative-looking term can still contain real main-effect content, and "look at the
  formula" doesn't reliably separate main effects from interactions.

## The catch: components aren't unique without added constraints

Given only "the components must sum back to $\hat f$," you can shuffle effect between a main effect and an
interaction arbitrarily. The book's most extreme illustration: for any 3-feature function, set
$\hat f_0 = 0.12$, $\hat f_1(\mathbf x) = 2x_1 + (\text{your shoe count})$ (an arbitrary, meaningless function),
zero out every other main effect and 2-way interaction, and then **define** the 3-way interaction term as
whatever is left over: $\hat f_{1,2,3} = \hat f(\mathbf x) - \sum_{S\subset P}\hat f_S(\mathbf x_S)$. This
"decomposition" is mathematically valid — it sums back to $\hat f$ — and completely useless as an
interpretation. Different decomposition methods differ precisely in *which extra constraints* they impose to
rule this out and make the components unique and meaningful.

| Method | Constraint / definition | Correlated-feature behavior |
|---|---|---|
| Functional ANOVA (Hooker 2004) | integrate over marginal (uniform) distribution; enforces zero-mean + full orthogonality | breaks down — extrapolates like PDP |
| Generalized functional ANOVA (Hooker 2007) | projects onto additive functions under a weight function; only *hierarchical* orthogonality | works, but entangles marginal effects (like an M-plot) |
| [[accumulated-local-effects]] | conditional-distribution differencing | robust; "pseudo-orthogonal" (applying the same ALE operator twice is a no-op; different operators annihilate each other), and hierarchically estimable without needing the joint distribution |
| Statistical regression models (linear regression, GAMs) | restrict *which* components are even fit (e.g. no interactions, or only additive splines) | a bottom-up alternative to top-down decomposition |
| Tree-ensemble decomposition (Yang et al. 2024) | aggregate leaf rules by which features they touch, then "purify" for zero-mean/orthogonality | attribution step reduces to [[shapley-values]]-like per-instance contributions |

## Functional ANOVA in detail

Requires $\hat f$ square-integrable. Each component is defined recursively:

$$\hat{f}_S(\mathbf{x}) = \int_{X_{-S}} \left(\hat{f}(\mathbf{x}) - \sum_{V \subset S}\hat{f}_V(\mathbf{x})\right) d\mathbb{P}(X_{-S})$$

Read right-to-left: integrate the prediction function over everything *not* in $S$ (assuming uniform
distributions from min to max), then subtract off every lower-order component that's a subset of $S$ (this
recursion is why you must compute the intercept first, then main effects, then pairs, in hierarchy order). The
intercept is simply $\hat f_0 = \int_X \hat f(\mathbf x)\, d\mathbb P(X)$ — the prediction function integrated
over the whole uniform input space. Hooker (2004) proves this construction satisfies three properties:

- **Zero means**: $\int \hat f_S(\mathbf x_S)\, d\mathbb P(X_S) = 0$ for every non-empty $S$ — every component
  is centered, so interpretation at a point is relative to the centered prediction, not the raw value.
- **Orthogonality**: $\int \hat f_S(\mathbf x_S)\hat f_V(\mathbf x_V)\, d\mathbb P(X)=0$ for $S\neq V$ —
  components share no information; e.g. $X_1$'s main effect and the $X_1$-$X_2$ interaction are uncorrelated,
  even though one is a subset of the other's feature index.
- **Variance decomposition**: total prediction variance splits exactly into the sum of each component's own
  variance, $\sigma^2(\hat f) = \sum_S \sigma^2_S(\hat f_S)$ — the "ANOVA" in the name, since classic ANOVA
  divides target-variable variance among predictor variables the same way.

The catch: integrating over an assumed *uniform* distribution when features are actually correlated creates the
same extrapolation problem as PDP — you evaluate combinations that don't occur in the real joint distribution.

## Generalized functional ANOVA

Hooker's 2007 fix for dependent features: instead of the strict integral formula above, define each component
as the solution to a least-squares projection of $\hat f$ onto the space of additive functions, weighted by
some function $w(\mathbf x)$:

$$\hat{f}_S(\mathbf{x}_S) = \arg\min_{g_S} \int \left(\hat{f}(\mathbf{x}) - \sum_{S \subset P} g_S(\mathbf{x}_S)\right)^2 w(\mathbf{x})\,d\mathbf{x}$$

This relaxes strict orthogonality to **hierarchical orthogonality**: for $S\subset U$, $\hat f_S$ must be
orthogonal to $\hat f_U$, but two feature sets that are *not* subsets of one another (e.g. $\{1,2\}$ and
$\{2,3\}$) need not be orthogonal to each other. Choosing $w$ as the uniform measure recovers plain functional
ANOVA; choosing $w$ as the true joint distribution would be ideal but that distribution is usually unknown and
hard to estimate — practically, one often starts from a uniform measure and simply cuts out regions with no
data. Estimation requires solving a coupled system of equations across components (not independently, not
hierarchically), making it computationally heavy.

## ALE as a decomposition, in detail

ALE gives a valid functional decomposition too — summing the intercept, all 1D ALE plots, all 2D ALE plots,
etc. reconstructs $\hat f$ — but with a different, weaker-than-full-orthogonality property Apley & Zhu call
**pseudo-orthogonality**. Define the operator $H_S$ that maps a function to its ALE component for feature
subset $S$ (e.g. $H_{1,2}(\hat f) = \hat f_{ALE,12}$). Two facts define pseudo-orthogonality: (1) applying the
*same* operator twice is a no-op — $H_{1,2}$ applied to $\hat f_{ALE,12}$ just returns $\hat f_{ALE,12}$
again; (2) applying two *different* operators in sequence annihilates to zero — $H_1$ applied to
$\hat f_{ALE,12}$ (or any $H_U$ applied to any $H_S(\hat f)$ with $S\neq U$) gives zero. In plain terms: the
ALE component for a feature set contains no trace of any other feature set's ALE component. Apley & Zhu argue
this is arguably *more* desirable than strict orthogonality because it doesn't require estimating the joint
distribution, and components can be computed hierarchically (the 2D ALE for features 1,2 only needs the two 1D
ALEs and the intercept, not a joint density).

## Does PDP give a valid decomposition?

No.

A PDP for feature subset $S$ always contains **all** lower-order effects baked in — the 2D PDP for
$\{1,2\}$ contains both main effects plus the interaction, all mixed together. Summing PDPs across subsets
therefore double-counts and doesn't reconstruct $\hat f$; it's not a valid decomposition as-is. You could fix
this by explicitly subtracting lower-order PD terms — but doing so is essentially reinventing functional ANOVA,
just using the marginal distribution (Monte Carlo estimated) instead of a uniform one.

## Decomposing tree ensembles (Yang et al. 2024)

A three-step recipe for e.g. XGBoost models: (1) **aggregation** — decompose each tree into per-leaf decision
rules, then sort all rules across all trees by which features they reference, collecting all rules touching
only $X_1$ to estimate $\hat f_1$, and so on; (2) **purification** — since this raw sorting isn't unique (a
rule's effect could be pushed into a higher-order interaction instead), apply zero-mean and orthogonality
constraints to pin the components down, the same axioms functional ANOVA uses; (3) **attribution** — compute
each data point's per-feature contribution from the purified components and aggregate for global importance;
these per-instance contributions turn out to be the same as [[shapley-values]]. The paper also proposes
training-time constraints (shallow max depth to cap interaction order, monotonicity constraints, fewer bins,
explicit interaction constraints) that make the resulting decomposition easier to interpret from the start,
plus a post-hoc pruning step for the decomposition itself.

## Statistical regression models: the bottom-up alternative

[[glm-gam]]s tie in here as a **bottom-up** counterpart to decomposition's top-down approach: instead of
decomposing a complex fitted function after the fact, restrict the model class up front so only some
components can exist at all. Plain linear regression, $\hat f(\mathbf x)=\beta_0+\beta_1 x_1+\ldots+\beta_p
x_p$, is a functional decomposition under two strong extra assumptions: no interaction terms whatsoever, and
each main effect constrained to be linear ($\hat f_j(x_j)=\beta_j x_j$). GAMs relax the linearity assumption via
splines while still excluding interactions by default (adding them back in, as in GA2M, is comparatively manual).
A subtlety worth flagging: a GAM's fitted components can genuinely disagree with what generalized functional
ANOVA or ALE would compute from a black-box model fit to the same data, whenever correlated features are
involved — the two families split main-effect vs. interaction credit differently, so don't expect them to
match just because both call something a "main effect."

## Why this framing matters for other methods

- [[permutation-feature-importance]]: permuting a feature destroys *every* component it appears in — main
  effect and all interaction terms containing it — which functional decomposition names as exactly why
  permutation importance conflates main-effect and interaction-driven importance into a single number.
- [[shapley-values]]: fairly redistribute all interaction components among the individual features involved in
  them — functional decomposition is the theory that explains *where* the interaction terms implied by the
  decomposition actually end up (spread across the relevant features' Shapley values) rather than sitting
  separately.
- [[feature-interaction]] (H-statistic): directly built on the PDP decomposition — it measures the share of
  variance attributable to the interaction component relative to the joint 2D partial dependence.

## Strengths

- The conceptual key that makes many other methods click into place — "interpretability infrastructure" more
  than a method you'd run on its own.
- Gives a principled, falsifiable definition of what an "interaction" even is, resolving the ambiguity the
  worked $x_1\cdot x_2$ example exposes.
- Viewed as a decomposition, ALE is fast, has software, and behaves well under correlation.

## Weaknesses

- **Exponential blowup** ($2^p$ components) makes anything beyond 2-way interactions computationally and
  visually intractable.
- **Each concrete method has its own failure mode**: functional ANOVA needs independence; generalized
  functional ANOVA is hard to estimate (coupled system of equations); ALE gives no variance decomposition;
  bottom-up regression models are manual and constrain predictive performance.
- **Better suited to tabular data** than text or image feature spaces.

## Related

- [[partial-dependence-plot]] — a non-orthogonal global-effect method built on this idea; contrast with why it
  fails to be a valid decomposition on its own
- [[accumulated-local-effects]] — the pseudo-orthogonal decomposition Molnar recommends in practice
- [[feature-interaction]] — H-statistic, quantifies the interaction components directly
- [[permutation-feature-importance]] — reinterpreted here as "destroying all components containing feature j"
- [[shapley-values]] — the per-instance fair-attribution answer to "where did the interaction terms go"
- [[glm-gam]] — the bottom-up, constrain-the-model-class alternative to top-down decomposition
