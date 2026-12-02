---
title: Partial Dependence Plot (PDP)
category: methods
subcategory: global-agnostic
chapter: 19
status: fleshed-out
tags: [feature-effect, visualization, marginal-distribution, correlated-features]
updated: 2026-12-02
---


# Partial Dependence Plot (PDP)

Source: Ch. 19 of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch19), [original](https://christophm.github.io/interpretable-ml-book/pdp.html))

## Core idea

A PDP shows the average effect of one (or two) features on a model's prediction, marginalizing over all
other features. Formally,

$$\hat{f}_S(\mathbf{x}_S) = \mathbb{E}_{X_C}[\hat{f}(\mathbf{x}_S, X_C)] = \int \hat{f}(\mathbf{x}_S, X_C)\, d\mathbb{P}(X_C)$$

$S$ is the feature (or pair) of interest, $C$ is everything else, treated as a random variable. Fix the
feature(s) of interest at a grid value, let everything else vary according to its real distribution, and
average the resulting predictions. Because the calculation intervenes on a feature and reads off the change
in prediction, Molnar describes it as having a **causal interpretation for the model** (not necessarily for
the real world) — it's the analogue of an intervention, not an observational correlation.

The partial function is estimated with a simple Monte Carlo average over the training data:

$$\hat{f}_S(\mathbf{x}_S) = \frac{1}{n}\sum_{i=1}^n \hat{f}(\mathbf{x}_S, \mathbf{x}_C^{(i)})$$

which is exactly the pointwise average of all [[individual-conditional-expectation]] (ICE) curves in the
dataset — PDP is the *global* summary, ICE is the *per-instance* disaggregation that reveals when the average
hides heterogeneous effects.

## Mechanics, step by step

1. Pick feature(s) $S$ (almost always one, sometimes two — see below) and a grid of values to evaluate.
2. For each grid value $v$: replace that feature's value for *every* instance in the dataset with $v$, keep
   all other feature values exactly as observed, run the whole modified dataset through the model, and average
   the predictions. This is the Monte Carlo estimate of the marginal expectation above.
3. Plot grid value vs. average prediction. For classification with probability outputs, plot one curve per
   class (or one plot per class).
4. **Categorical features**: no grid needed — compute one number per category by forcing every instance to
   that category and averaging. E.g. for the book's bike-rental data, forcing every day to "summer" and
   averaging gives the PDP value at "summer"; repeat for the other three seasons.

Because $S$ produces a 2D plot (one feature) or a 3D plot/heatmap (two features), and human perception maxes
out around 3 dimensions, the effective ceiling is two features in $S$ — this is a visualization limit, not a
mathematical one; higher-order PDPs are computable, just not interpretable.

## Worked examples from the book

- **Bike rentals** (random forest, weather + calendar features): temperature's PDP rises steadily with
  temperature, flattens around 20°C, and even dips slightly near 30°C. Humidity above ~60% depresses predicted
  rentals; higher wind speed reduces rentals too, except for an odd flat/rising stretch between 25–35 km/h —
  which the book attributes to sparse training data in that range rather than a real effect (a preview of the
  extrapolation problem [[accumulated-local-effects]] addresses head-on).
- **Season** (categorical): all four seasons give similar predicted counts except winter (clearly lower) and
  spring (slightly lower) — a four-bar PDP rather than a curve.
- **Penguin sex classification** (P(female) from body measurements, random forest vs. logistic regression):
  heavier penguins and penguins with deeper bills are predicted less likely to be female. But this 2D PDP
  pools all three penguin species together, which the book flags as a real problem — subsetting the data by
  species and computing separate PDPs per species reveals a much more nuanced picture (e.g. weight barely
  matters for Chinstrap but matters a lot for Adelie and Gentoo), illustrating how one aggregate PDP can average
  away meaningfully different subgroup behavior. The random forest's PDP is also visibly "ruggeder" and pulled
  toward the mean compared to the smoother logistic regression curve, a basis-function artifact of trees.
- **Two-feature PDP** (bill depth × bill length, random forest): shows a genuine interaction — at small bill
  depths, bill length barely changes the prediction, but at larger bill depths, longer bills push P(female)
  down noticeably.

## PDP-based feature importance

Greenwell, Boehmke & McCarthy (2018) proposed scoring importance from how much a PDP curve deviates from its
own average. For numerical features (standard-deviation-like formula over the $K$ unique values):

$$I(\mathbf{x}_S) = \sqrt{\frac{1}{K-1}\sum_{k=1}^K \left(\hat{f}_S(\mathbf{x}_S^{(k)}) - \frac{1}{K}\sum_{k=1}^K \hat{f}_S(\mathbf{x}_S^{(k)})\right)^2}$$

For categorical features, the simpler "range rule": range of the PDP values across categories, divided by 4
(from the normal-distribution heuristic that ~95% of a distribution's mass sits within ±2 SD, so range/4
roughly approximates one SD, generally an underestimate). This measure only captures the **main effect**: a
feature can be very important via [[permutation-feature-importance]] yet have a nearly flat PDP if its
influence is almost entirely interaction-driven — the PDP-importance number would then misleadingly read as
"unimportant." It's also sensitive to how many unique values a feature has, since each unique value gets equal
weight in the deviation sum regardless of how many instances share it.

## Strengths

- **Intuitive**: "what would the model predict on average if everyone had this feature value" — the book notes
  lay audiences pick this up quickly.
- **Clear interpretation when uncorrelated**: if $S$ is independent of the rest, the PDP is exactly how the
  average prediction changes as the feature changes.
- **Easy to implement.**
- **Causal interpretation for the model**: because computation is an intervention (force the value, don't
  condition on it), the resulting curve describes a causal relationship between feature and prediction *inside
  the model* — not automatically a causal claim about the real world.

## Weaknesses — the correlation problem

The **core flaw**, and the reason [[accumulated-local-effects]] (ALE) exists: PDP assumes independence between
$X_S$ and $X_C$. Under correlation, forcing $X_S$ to a grid value while sampling $X_C$ from its full marginal
distribution creates combinations that never occur in reality — the book's example is predicting walking speed
from height and weight: computing the PDP at height = 200 cm averages over the *entire* marginal distribution of
weight, including values like 50 kg, an impossible combination for a 2-meter person. The model gets queried on
out-of-distribution, extrapolated inputs, and the resulting curve can be badly biased by however the model
happens to behave in territory it never saw during training. ALE fixes this by differencing predictions over
the *conditional* distribution instead of averaging over the marginal — see [[accumulated-local-effects]] for
the full three-way contrast (PDP vs. M-plots vs. ALE) and the canonical "weird prediction in an unobserved
region" worked example.

Other limitations, in full:

- **Max ~2 visualizable features** — a limitation of 2D/3D display and human perception, not of the math;
  higher-order PDPs are computable but not interpretable.
- **Can hide the feature distribution.** A PDP with no rug/histogram overlay invites over-interpreting regions
  with almost no supporting data (as in the bike-wind-speed example above). Overlaying a rug plot or histogram
  is the recommended fix.
- **Heterogeneous effects can be hidden.** If half the instances have a positive slope and half negative, the
  averages can cancel to a flat line that looks like "no effect" when in fact the feature matters a lot, just
  in opposite directions for different subgroups. ICE curves reveal *that* this is happening (curves fanning
  out or crossing) but not *when* — i.e., they don't identify which subgroup flips sign. Regional/grouped PDP
  variants (Herbinger et al. 2022/2024; Britton 2019) partition the data by a conditioning feature and compute
  subgroup-specific PDPs, directly surfacing the condition under which the effect flips sign.
- Model complexity interacts with PDP trustworthiness: the book suggests that reducing tree depth, adding
  monotonicity constraints, or otherwise optimizing for lower interaction/sparsity (Molnar, Casalicchio & Bischl
  2020) makes PDPs easier to interpret correctly, independent of the correlation issue.

## Computational cost

$O(n \times k)$ predictions for $k$ grid points — cheap in absolute terms, but ALE is asymptotically *faster*
still, since its number of "intervals" is capped by $n$ rather than by an arbitrary grid resolution multiplied
by $n$ (see [[accumulated-local-effects]] for the exact comparison).

## Theoretical grounding

PDP is one instance of [[functional-decomposition]] — decomposing $\hat{f}$ into main effects and interactions
— but PDP is notably **not** a valid orthogonal decomposition on its own: a 2D PDP for features $j,k$ still
contains the 1D main effects baked into it, so summing PDPs over feature subsets double-counts and does not
reconstruct $\hat{f}$. You would have to explicitly subtract the lower-order terms to turn it into a proper
decomposition — which is essentially what functional ANOVA does.

## Software

R: `iml`, `pdp`, `DALEX`. Python: built into `scikit-learn`, plus `PDPBox`, `effector` (which also implements
regional PDPs), and the PiML toolbox.

## Related

- [[accumulated-local-effects]] — the corrected, correlation-robust alternative; read this pairing first
- [[individual-conditional-expectation]] — the per-instance curves PDP averages over
- [[functional-decomposition]] — the theoretical umbrella; PDP is a non-orthogonal instance of it
- [[feature-interaction]] — H-statistic, built on the same partial-dependence decomposition
- [[permutation-feature-importance]] — a rival importance measure that does capture interactions, unlike
  PDP-based importance
- [[fidelity]] — a PDP's fidelity degrades exactly when the independence assumption breaks
- [[glm-gam]] — a linear model's PDP is always linear by construction; a useful sanity check for how PDP
  behaves on a model you already understand
- [[pdp-ice-ale]] — comparison page: PDP vs ICE vs ALE, and when to use which
