---
title: Individual Conditional Expectation (ICE)
category: methods
subcategory: local-agnostic
chapter: 13
status: fleshed-out
tags: [local-explanation, feature-effect, heterogeneity, visualization]
updated: 2026-12-02
---


# Individual Conditional Expectation (ICE)

Source: Ch. 13 of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch13), [original](https://christophm.github.io/interpretable-ml-book/ice.html))

## Core idea

An ICE plot (Goldstein et al. 2015) draws one [[ceteris-paribus]] curve *per instance* in the dataset, overlaid
on the same axes: for each data point, vary one feature across a grid, hold everything else at that point's
observed values, and plot the resulting prediction curve. In other words, ICE plots are all the ceteris-paribus
curves for a dataset, in one plot. Where [[partial-dependence-plot]] (PDP) shows only the *average* of these
curves, ICE shows the full spread — so it's the diagnostic tool for exactly the failure mode a PDP is blind to:
**heterogeneous effects** that cancel out on average (half the instances have a rising slope, half a falling
one, and the PDP looks perfectly flat even though no individual instance behaves that way).

## Mechanics

The per-curve computation is identical to ceteris paribus: for feature $j$, replace it with a grid of values,
predict, plot — just run for every instance and overlaid together. Two variants address specific reading
problems:

- **Centered ICE (c-ICE)**: anchor every curve to 0 at a reference point $a$ (usually the low end of the
  feature's range), plotting the *difference* from that anchor prediction instead of the raw prediction:
  $$ICE^{(i)}_j(x_j) = \hat{f}(x_j, \mathbf{x}^{(i)}_{-j}) - \hat{f}(a, \mathbf{x}^{(i)}_{-j})$$
  This makes it far easier to compare the *shapes* of curves that start at very different baseline
  predictions — e.g. in the book's bike-rental example, centering on the observed minimum temperature turns a
  tangle of curves at different heights into directly comparable trajectories.
- **Derivative ICE (d-ICE)**: plot $\partial\hat{f}/\partial x_j$ instead of $\hat{f}$ itself. If feature $X_j$
  doesn't interact with the rest of the features, the prediction function factors as
  $\hat{f}(\mathbf{x}) = g(x_j) + h(\mathbf{x}_{-j})$, so $\partial\hat{f}/\partial x_j = g'(x_j)$ is the *same
  for every instance*. Divergence among instances' derivative curves is therefore direct evidence of an
  interaction between $X_j$ and other features; showing the standard deviation of the derivative across
  instances highlights *where* along the feature range the heterogeneity concentrates. Informative, but the
  book flags it as slow to compute and rarely used in practice as a result.

## Worked examples from the book

- **Bike rentals** (random forest): ICE plots for temperature, humidity, and windspeed all show curves that
  "follow the same course" — no obvious interactions, a case where ICE mainly *confirms* the PDP is a fair
  summary rather than revealing hidden heterogeneity.
- **Coloring by a third variable reveals interactions that overlaying alone would hide.** Coloring the humidity
  ICE curves by season shows two things at once: different seasons have different "intercepts" (winter days
  predict fewer rentals regardless of humidity; summer the most), *and* the humidity effect's shape itself
  differs by season — in winter, rising humidity only mildly reduces the prediction; in summer, the curve stays
  flat between 20–60% relative humidity and then drops sharply above 60%; spring/fall look like a blend of both
  patterns. A caveat that comes with this: overlaid boxplots of the humidity distribution per season show very
  few summer/fall days at low humidity, so those tails of the curve shouldn't be over-interpreted.
- **Penguin sex classification** (random forest, P(female) vs. `bill_length_mm`): the resulting ICE plot is
  described as "rather ugly" — because the model is confident for most penguins, the curves jump abruptly
  between 0 and 1 rather than sweeping smoothly, a reminder that ICE plots are only as visually clean as the
  underlying model's behavior.

## Strengths

- **Immediately intuitive** — one line per instance, no extra machinery beyond ceteris paribus.
- **The only cheap way to uncover heterogeneous relationships** hidden inside a PDP average — this is ICE's
  entire reason for existing as a separate method rather than just "the PDP."

## Limitations

- **Only one feature meaningfully visualizable at a time** — two features would require overlaying surfaces
  per instance, which is unreadable.
- **Same correlation problem as CP/PDP**: points far from an instance's observed value for a correlated feature
  can be unrealistic combinations that never occur in the joint distribution.
- **Overplotting**: hundreds of overlapping lines become an unreadable smear. Fixes: add transparency, plot only
  a sample of instances, or color by a third variable to reveal interactions (as in the season example above).
- **Doesn't show the average on its own** — pair with a [[partial-dependence-plot]] overlay to see both the
  central tendency and the spread simultaneously; this pairing is the book's standard recommendation, not an
  afterthought.

## Software

Implemented in R's `iml`, `ICEbox`, and `pdp` packages, and conceptually similar to R's `condvis`; in Python,
available via PiML (Sudjianto et al. 2023).

## Related

- [[ceteris-paribus]] — the single-instance building block ICE aggregates; read together
- [[partial-dependence-plot]] — the global analogue; ICE is PDP's per-instance disaggregation, and the two are
  meant to be read together (PDP for the average, ICE for the spread)
- [[accumulated-local-effects]] — the correlation-robust alternative at the global-average level, addressing
  the same unrealistic-combination problem that afflicts ICE curves locally
- [[shapley-values]] / [[shap]] — attribution methods that quantify *how much* a feature contributed, whereas
  ICE shows *how sensitive* the prediction is to that feature locally; Molnar explicitly recommends pairing
  Shapley-value explanations with ICE/CP for the fuller picture
- [[pdp-ice-ale]] — comparison page: PDP vs ICE vs ALE, and when to use which
