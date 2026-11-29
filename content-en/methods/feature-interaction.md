---
title: Feature Interaction
category: methods
subcategory: global-agnostic
chapter: 21
status: fleshed-out
tags: [h-statistic, interaction, variance-decomposition, friedman-popescu]
updated: 2026-07-23
---


# Feature Interaction

Source: Ch. 21 of the book ([raw](https://christophm.github.io/interpretable-ml-book/interaction.html), [original](https://christophm.github.io/interpretable-ml-book/interaction.html))

## Core idea

Two features "interact" when the effect of one on the prediction depends on the value of the other — the
prediction can't be written as a sum of independent single-feature effects. Molnar frames this with Aristotle:
"the whole is greater than the sum of its parts" whenever interactions are present.

**Worked toy example (house price, two binary features):** Without interaction, size (+100,000 if big) and
location (+50,000 if good) simply add on top of a base of 150,000 — a big house in a good location is
150,000+100,000+50,000 = 300,000, and the size effect (+100,000) is the same regardless of location. With
interaction, the same table might instead show a big house in a good location at 400,000: decomposing gives the
same base and main effects, but now needs an extra +100,000 "interaction" term that only applies when *both*
"big" and "good location" hold simultaneously — the effect of making a house big now depends on whether the
location is good, which is the definition of an interaction.

Friedman & Popescu's **H-statistic** (2008) quantifies interaction strength by building directly on the same
[[partial-dependence-plot]] decomposition that underlies [[functional-decomposition]]: if features $j$ and $k$
don't interact, the 2D partial dependence factors as a sum of the two 1D partial dependencies (assuming they're
centered at zero):

$$PD_{jk}(x_j,x_k) = PD_j(x_j) + PD_k(x_k)$$

and likewise, if feature $j$ doesn't interact with *anything*, the whole prediction function factors as
$\hat f(\mathbf{x}) = PD_j(x_j) + PD_{-j}(\mathbf{x}_{-j})$.

## The H-statistic formula, explained term by term

The two-way H-statistic measures how much of the variance in the joint 2D partial dependence is **not**
explained by the additive (no-interaction) approximation:

$$H^2_{jk} = \frac{\sum_i \left[PD_{jk}(x_j^{(i)},x_k^{(i)}) - PD_j(x_j^{(i)}) - PD_k(x_k^{(i)})\right]^2}{\sum_i PD_{jk}(x_j^{(i)},x_k^{(i)})^2}$$

- **Numerator**: at every data point, take the *actual* joint partial dependence and subtract what it would be
  if $j$ and $k$ didn't interact (sum of the two marginal PDs); square and sum this "leftover" across all $n$
  points. This is literally the sum-of-squared-residuals from fitting an additive model to the joint PD surface.
- **Denominator**: sum of squared values of the actual joint PD itself — a normalizer that puts the leftover on
  a 0-to-1-ish scale, expressing it as a *share of variance*.

The analogous **total interaction statistic** $H_j^2$ compares the full prediction function $\hat f(\mathbf x)$
against $PD_j(x_j) + PD_{-j}(\mathbf{x}_{-j})$, i.e. asks whether feature $j$ interacts with *anything else at
all*, not just one specific partner.

## Reading the numbers

$H^2=0$ means no interaction (the additive approximation perfectly matches the joint PD). $H^2=1$ means the
*entire* joint effect comes from the interaction — each individual $PD_j$ and $PD_k$ is flat/constant, and all
of the variation in the joint surface is interaction-driven. $H^2$ **can exceed 1** in pathological cases (when
the 2-way interaction's own variance is larger than the variance of the 2D joint PD itself) — a known
interpretability wrinkle the book flags without a clean fix. Because it's a variance ratio, it's dimensionless
and comparable across features and even across different models, unlike a raw prediction-scale quantity.

## Worked example: penguin sex classification

Random forest predicting P(female) from body measurements: body mass has the *highest total* interaction
strength ($H^2_j$) of any feature. Drilling into body mass's pairwise interactions specifically shows it
interacts most with bill depth and with species. Splitting the analysis by species further reveals the
interaction strengths themselves differ noticeably across species — a reminder that "interaction strength"
computed on pooled data can itself be an average hiding species-specific structure, echoing the same
pooling-vs-subgroup lesson that shows up repeatedly in [[partial-dependence-plot]] and
[[permutation-feature-importance]].

## Mechanical cost

Expensive: computing $PD_{jk}$ at every one of the $n$ data points, where each PD estimate itself averages over
all $n$ points, gives roughly $2n^2$ predict calls for the pairwise statistic and $3n^2$ for the total
statistic. Sampling a subset of points reduces cost but increases variance in the PD estimates, which
destabilizes the H-statistic — the book recommends repeating the computation to check stability whenever
sampling is used. Friedman & Popescu also proposed a significance test (null hypothesis: no interaction), but
it requires being able to force a model to have no interaction between two given features for comparison, which
isn't possible for arbitrary model types — so the test is **model-specific**, not model-agnostic, and isn't
covered in depth. The statistic generalizes to classification whenever the prediction is a probability, and in
principle to interactions among 3+ features, though those are rarely computed in practice.

## Worked pitfall: spurious interactions

If two features' total joint effect is weak — i.e. the denominator (variance of $PD_{jk}$) is small — then even
small amounts of noise in the numerator can inflate $H^2$ into looking like a "strong" interaction between two
features that barely matter to the model at all. This gets worse under correlation. Fix: inspect the
**unnormalized** statistic, the square root of the numerator alone,

$$H^*_{jk} = \sqrt{\sum_i \left[PD_{jk}(x_j^{(i)},x_k^{(i)}) - PD_j(x_j^{(i)}) - PD_k(x_k^{(i)})\right]^2}$$

(Inglis, Parnell & Hurley 2022), which puts the interaction magnitude on the scale of the response itself
rather than as a ratio that can blow up when the denominator is tiny.

## Strengths

- **Grounded in the same decomposition theory as PDP/ALE** — not an ad hoc heuristic.
- **Meaningful, comparable, scale-free interpretation** as "share of variance," usable across features and
  across models.
- **Detects any functional form of interaction**, regardless of its particular shape, and generalizes in
  principle to 3+ features.

## Weaknesses (complete list)

- **Computationally expensive** ($O(n^2)$ predict calls); sampling trades cost for instability.
- **Estimates carry sampling variance** whenever not all data points are used — repeat runs to check stability.
- **No model-agnostic significance test** — "how big is big enough to call a real interaction" is left
  subjective.
- **$H^2$ can exceed 1**, complicating interpretation.
- **Spurious/inflated values** when the total effect of two features is weak (small denominator) — worse under
  correlated features; use the unnormalized $H^*$ as a check.
- **Same independence assumption as PDP**: correlated features cause the same extrapolation problem, since the
  statistic is implicitly built on marginal PD's independent-shuffling assumption — correlated features can
  drive up the H-statistic even absent a "real" interaction.
- **Tells you that features interact, not how** — pair the H-statistic with a 2D [[partial-dependence-plot]]
  (or 2D ALE, correlation-robust) to actually see the shape of the interaction.
- Occasionally gives counter-intuitive results on small simulated examples — an anecdotal observation in the
  book, not a formal proof of a flaw, but worth keeping in mind before over-trusting a single run.

## Alternatives mentioned

- **Variable Interaction Networks** (VIN; Hooker 2004): decomposes the prediction function into a network of
  main effects and interactions, visualized as a graph — no maintained software exists for it.
- **Greenwell/Boehmke/McCarthy's PD-variance approach**: measures one feature's importance (defined as PD
  variance) *conditional on* fixed values of another feature; if that conditional importance varies a lot
  across the other feature's values, the two interact. Implemented in the R `vip` package, which also covers
  PDPs and permutation-style feature importance.

## Software

R: `iml` (used for the book's examples), `pre` (RuleFit + H-statistic), `gbm` (gradient boosted models). Python:
PiML.

## Related

- [[partial-dependence-plot]] — the H-statistic is literally computed from PD functions, and inherits PDP's
  correlation/extrapolation assumption
- [[functional-decomposition]] — the general theory of decomposing $\hat{f}$ into main effects + interactions
  that the H-statistic operationalizes for pairs and singles
- [[accumulated-local-effects]] — 2D ALE plots are a correlation-robust alternative way to see (and isolate)
  interaction shape, without the PD independence assumption
- [[rulefit]] — an interpretable model class explicitly designed to capture interactions as rules, a modeling
  alternative to detecting interactions post hoc
