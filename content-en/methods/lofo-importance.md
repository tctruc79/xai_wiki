---
title: Leave One Feature Out (LOFO) Importance
category: methods
subcategory: global-agnostic
chapter: 24
status: fleshed-out
tags: [feature-importance, retraining, feature-selection, conditional-importance]
updated: 2026-12-02
---


# Leave One Feature Out (LOFO) Importance

Source: Ch. 24 of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch24), [original](https://christophm.github.io/interpretable-ml-book/lofo.html))

## Core idea

LOFO (also called LOCO, "leave one covariate out") measures a feature's importance by **removing it from the
training data and retraining the model from scratch**, then comparing the retrained model's test error to the
original model's. If performance gets worse without the feature, it was important; if performance is unchanged
or even improves, it wasn't — LOFO importance can be negative, a signal that dropping the feature actually
*helps*. Because a brand-new model is fit each time, importance is inherently **conditional on whatever other
features remain** — this is the fundamental mechanism difference from [[permutation-feature-importance]] (PFI),
which never touches the model at all (see the contrast table below, mirrored on the PFI page).

## Mechanics, step by step (the book's formal algorithm)

Inputs: trained model $\hat f$, training data $(\mathbf X_{train}, \mathbf y_{train})$, test data
$(\mathbf X_{test}, \mathbf y_{test})$, error measure $L$.

1. Compute the baseline error of the original model: $e_{orig} = \frac{1}{n_{test}}\sum_i L(y_{test}^{(i)}, \hat f(x_{test}^{(i)}))$.
2. For each feature $j \in \{1,\ldots,p\}$: drop column $j$ from both train and test sets, train a brand-new
   model $\hat f_{-j}$ on the reduced training data, and measure its error $e_{-j}$ on the reduced test set.
3. Importance $LOFO_j = e_{-j}/e_{orig}$ (ratio) or $e_{-j}-e_{orig}$ (difference) — for "larger is better"
   metrics like accuracy, flip the sign of the difference (or invert the ratio) so higher still reads as "more
   important."
4. Sort and visualize by descending importance.

This requires $p$ full retrains — the dominant cost, especially compared to PFI's single extra prediction pass
per feature (no retraining at all).

## Worked examples from the book

- **Bike rentals** (random forest): temperature and the count from two days prior come out as the most
  important features. The holiday indicator shows *negative* importance — meaning the retrained model without
  it actually performs *better*, a direct, actionable "drop this feature" signal.
- **The `temp_copy` experiment (the book's key correlation demonstration)**: duplicate the temperature feature
  exactly (`temp_copy` = `temp`, perfect correlation) and recompute LOFO for both. Both collapse toward zero
  importance. Removing *either* one costs nothing, because the other still carries the exact same information
  — that's the correct, conditional-logic answer ("given the other features, this one adds nothing"), but it's
  easy to misread as "the model doesn't use temperature at all," which is false; the model uses temperature
  heavily, it just has two equally good ways to access it. Practical takeaways the book draws from this: (1)
  study feature correlations *before* trusting a LOFO ranking; (2) LOFO only tells you about removing features
  **one at a time** — it says nothing about what happens if you drop two correlated features *together*, which
  would require a "leave-two-out" (LTFO) extension.
- **Penguin sex classification** (random forest, accuracy — note the sign flip needed since accuracy is
  "larger is better"): bill depth comes out as most important. LOFO also suggests `species` and
  `flipper_length` could safely be dropped — but the book flags a caveat: you'd likely still want to *keep*
  `species` in practice, since the model needs it to distinguish between species even if LOFO's error-based
  measure doesn't reward that directly.

## LOFO vs. PFI — interpretation shift

Both are performance-based, "remove information and measure the damage" measures, and both work one feature at
a time in their simplest form. But they diverge in what exactly gets "removed" and therefore what the resulting
number means. LOFO's conditional interpretation ("this feature's *additional* value given the others") sits
philosophically closest to *conditional* PFI, not marginal PFI. Mechanically, though, they still differ:
conditional PFI always probes one fixed, already-trained model; LOFO produces $p$ *different* retrained models,
so its result reflects both the original model's behavior *and* how the specific learning algorithm reacts to
losing a column — a decision tree, for instance, might restructure its splits entirely once a feature vanishes.
LOFO is therefore better suited to feature-selection or understand-the-phenomenon questions where retraining is
acceptable, and comparatively weaker for auditing one specific, already-deployed model, since results are
entangled with the learning algorithm's own adaptivity, not purely the original model's reliance.

## Strengths (complete list)

- **Simple to implement** — no library required, the book's own examples are just retrain-and-diff; a Python
  implementation exists but isn't necessary.
- **Directly actionable for feature selection**: negative or near-zero importance is a fairly direct "safe to
  drop" signal — but must be done one feature at a time, sequentially (compute LOFO, drop the least important,
  recompute LOFO on the reduced feature set, repeat), since correlated features interact under joint removal.
  A "leave two features out" (LTFO) variant exists for shared/joint importance.
- **Doesn't create unrealistic data points.** Unlike marginal PFI or PDP, LOFO never probes the model with newly
  sampled or manipulated feature combinations — it just omits a real column entirely, so there's no
  correlation-induced extrapolation issue in *how* the data used to compute importance is constructed.
- **Useful when the interpretive target is the phenomenon or the learning algorithm** rather than one frozen
  model — feature-selection and modeling-phase workflows are a natural fit.

## Weaknesses (complete list)

- **Expensive**: $p$ full retrains, the dominant cost versus PFI's single-pass-per-feature approach.
- **Not ideal for auditing a specific deployed model** — since the interpretation is entangled with how the
  learning algorithm reacts to fewer features (potentially very different trees/splits), not purely the
  original model's own behavior.
- **Ambiguous hyperparameter handling**: reuse the original model's hyperparameters for every retrain (cheaper,
  keeps the focus closer to the original model) or re-tune hyperparameters for each of the $p$ reduced models
  (far more expensive, but more informative for feature-selection questions since it removes model-search noise
  as a confound)? The book leaves this an open, cost/informativeness trade-off rather than resolving it.
- **Correlated features get systematically low (even negative) LOFO importance** — the flip side of PFI's own
  correlation pitfall; requires studying feature correlations before trusting a ranking, exactly as the
  `temp_copy` example shows.
- **Subject to training randomness on top of data-sample randomness** — every retrain reintroduces whatever
  stochasticity the learning algorithm has (random initialization, bootstrap sampling, etc.), an extra noise
  source PFI doesn't have since it never retrains.

## Software and alternatives

A [Python implementation](https://github.com/aerdem4/lofo-importance) exists, though the book notes it's easy
to implement yourself. Alternatives: [[permutation-feature-importance]]'s conditional variant; or permute
(rather than drop) the feature and *then* retrain, which keeps the same number of input features across
comparisons at the cost of adding the permutation's own randomness as a further noise source. "Backward
sequential feature selection" is essentially LOFO with iterative removal built in as the stopping procedure.

## Related

- [[permutation-feature-importance]] — the perturb-not-retrain sibling; see that page for the full
  mechanism/interpretation contrast table (mirrored here)
- [[functional-decomposition]] and [[feature-interaction]] — background for why correlated/interacting features
  distort *any* one-at-a-time importance measure, LOFO included
- [[surrogate-models]] — a different way retraining shows up in interpretability: fitting a *simpler* model to
  the black box's predictions, rather than retraining the same model class minus a feature
- [[feature-importance-methods]] — comparison page: PFI vs LOFO vs SHAP importance
