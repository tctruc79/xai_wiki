---
title: Permutation Feature Importance
category: methods
subcategory: global-agnostic
chapter: 23
status: fleshed-out
tags: [feature-importance, model-reliance, permutation, conditional-vs-marginal]
updated: 2026-12-02
---


# Permutation Feature Importance (PFI)

Source: Ch. 23 of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch23), [original](https://christophm.github.io/interpretable-ml-book/feature-importance.html))

## Core idea

A feature is important if shuffling (permuting) its values across instances — breaking its link to the true
outcome while leaving its marginal distribution intact — increases the model's prediction error. If the model
didn't rely on the feature, scrambling it changes nothing. Introduced by Breiman (2001) for random forests;
generalized to any model as "model reliance" by Fisher, Rudin & Dominici (2019).

## Mechanics, step by step (Fisher, Rudin & Dominici's algorithm)

Inputs: trained model $\hat f$, feature matrix $\mathbf X$, target $\mathbf y$, error/loss measure $L$.

1. Compute the baseline error on held-out data: $e_{orig} = \frac{1}{n_{test}}\sum_i L(y^{(i)}, \hat f(x^{(i)}))$.
2. For each feature $j$: permute (shuffle) just column $j$ across the instances to get $\mathbf X_{perm,j}$ —
   this breaks feature $j$'s association with the true outcome while leaving its marginal distribution of
   values intact. Predict on the permuted data and compute $e_{perm,j}$.
3. Importance $FI_j = e_{perm,j}/e_{orig}$ (ratio) or $e_{perm,j}-e_{orig}$ (difference). For "larger is better"
   metrics like accuracy or AUC, swap the roles in the ratio/difference so that higher still means "more
   important."
4. Sort features by descending importance.

Fisher, Rudin & Dominici note that "swap feature $j$'s values between two random halves of the data" is
equivalent to a simple permutation; for a more accurate (if far more expensive) estimate, you can instead pair
every instance with every *other* instance's value of feature $j$ ($n(n-1)$ pairs) — recommended only if you
genuinely need very precise estimates, since it multiplies compute substantially.

**Always compute on unseen (test) data.** Computing on training data lets an overfit model make an irrelevant
feature look important, because the model may have memorized noise tied to that feature on the training set
specifically. Because shuffling is random, importance estimates vary run to run — repeat and average for a
stable estimate, which adds compute cost.

## Worked examples from the book

- **Bike rentals** (SVM, mean absolute error): the most important feature was the two-day-prior rental count;
  the least important was the holiday indicator.
- **Penguin sex** (three separate logistic regressions, one per species, treated as a single black-box
  function; log loss): body mass was most important, increasing error by a factor of ~15.4 when permuted.
  Interestingly, `species` itself also showed importance — even though three separate per-species models were
  trained — because from the outside, `species` is just another input feature that internally routes each
  instance to the right sub-model, so permuting it sends penguins to the wrong species-specific model.
- **Group-wise PFI by species**: because body-mass PFI computed globally mixes body masses across species,
  subsetting the data by species before permuting (i.e. only ever swapping body-mass values *within* a species)
  reduces — but does not eliminate — the correlation problem (a heavy Gentoo can still get "assigned" a flipper
  length typical of a much lighter bird). Once subset, the picture changes noticeably: body mass turns out
  highly important for Gentoo, much less so for Adelie, and least of all for Chinstrap — a species-level
  breakdown invisible in the pooled PFI number.

## Conditional vs. marginal PFI

Plain (marginal) PFI samples the permuted feature from its *marginal* distribution, so under correlation it —
like [[partial-dependence-plot]] — creates unrealistic combinations (e.g. a person 2m tall paired with an
outlier's weight). Conditional PFI instead samples from $\mathbb{P}(X_j \mid X_{-j})$. Options the book
mentions for approximating this conditional sampling (itself a hard sub-problem, arguably harder than the
original modeling task):

- **Subgroup PFI** (Molnar et al. 2023, Molnar's own proposed fix): split the data into subgroups based on
  correlated features and compute PFI within each subgroup, then aggregate — keeps a marginal-style
  interpretation while reducing (not eliminating) the correlation issue, as the penguin/species example shows.
- **Matching and imputation techniques** (Fisher, Rudin & Dominici 2019).
- **Knockoffs** (Watson & Wright 2021).
- **Model-specific conditional importance for random forests** (Debeer & Strobl 2020, building on Breiman's
  original random forest importance).

The two variants have genuinely different meanings: marginal PFI asks "how much does the model rely on this
feature's information," conditional PFI asks "how much does the model rely on the information *unique* to this
feature, not already available via correlated features." **Strongly correlated features get systematically
lower conditional importance even when heavily used** — a pitfall worth remembering symmetrically with LOFO's
version of the same effect (see below). Molnar states a preference for the subgroup approach specifically
because it preserves a marginal-style, easier-to-communicate interpretation.

## PFI vs. LOFO — the key contrast

Both measure importance by "removing" a feature's contribution and comparing error, but they differ
fundamentally in mechanism:

| | Permutation (PFI) | [[lofo-importance]] (LOFO) |
|---|---|---|
| How the feature is "removed" | shuffled, model unchanged | dropped from data, **model retrained** |
| Cost | one pass per feature, no retraining | full retrain per feature — much more expensive |
| Interpretation | how much the *fitted model* relies on the feature (marginal, unless conditional variant used) | conditional: the feature's *additional* value given the others, filtered through the learning algorithm's own reaction to one fewer column |
| Correlated features | biased/unrealistic inputs (marginal version) | importance is suppressed toward zero for any near-duplicate feature, since removing it costs nothing the other one can't supply |
| What's being interpreted | this specific trained model | as much the learning algorithm as the model |

Rule of thumb from the book: use PFI when you want to audit *this* model without retraining costs; use LOFO
when your interest is closer to the underlying phenomenon or feature selection and retraining is affordable.
Philosophically, LOFO's conditional flavor sits closer to *conditional* PFI than to marginal PFI, but the two
still diverge mechanically: conditional PFI still probes one fixed model, while LOFO produces $p$ different
retrained models.

## Strengths (complete list)

- **Intuitive interpretation**: importance = error increase from destroying a feature's information.
- **Highly compressed, global summary** of model behavior.
- **Great for data insight**: because it's tied to predictive error, a feature useless for the actual
  prediction task gets importance near zero in expectation even if the model overfits on it — unlike
  variance-based measures such as [[shap]] importance, which can assign a spuriously overfit feature high
  importance simply because varying it changes the output a lot.
- **Ratio form is comparable across problems.**
- **Automatically captures interaction effects**, since permuting also breaks any interaction the feature was
  part of — though this also means the importances of interacting features don't sum to the total performance
  drop (only in the no-interaction case, e.g. a purely linear model, do they add up approximately).
- **No retraining required** — a major cost advantage over LOFO, which needs a full retrain per feature.

## Weaknesses (complete list)

- **Requires ground-truth labels** — can't be computed from just a model and unlabeled data.
- **Tied to a loss function** — tells you the *magnitude* of impact on error, not the *direction* or shape of
  the feature's effect on the prediction (does increasing the feature raise or lower the prediction? PFI alone
  can't say).
- **Random by construction** — repeat runs needed for a stable estimate, at added compute cost.
- **Marginal version is biased under correlated features** — same unrealistic-instance problem as PDP.
- **Correlated features "split" importance.** Worked example from the book: predicting rain probability with
  8am temperature as the single most important feature. Add a 9am temperature reading, near-perfectly
  correlated with 8am's — different trees in a random forest now lean on either or both, and *both* temperature
  features drop from the top of the importance list into the middle, even though the model's actual behavior
  barely changed. This makes practical workflows like "audit only the top-3 most important features for
  measurement errors" fragile: adding a near-duplicate feature can silently kick a genuinely important feature
  out of the audited set.

## Related

- [[lofo-importance]] — the retrain-based sibling measure, contrasted at length above
- [[partial-dependence-plot]] — PDP-based feature importance is a rival, non-loss-based importance measure with
  the opposite bias profile (misses interaction-only importance; doesn't need labels)
- [[functional-decomposition]] — explains permutation importance as destroying every component (main effect +
  interactions) that contains the feature
- [[feature-interaction]] — H-statistic quantifies exactly the interaction terms PFI conflates into a single
  number per feature
- [[shap]] — a variance-based importance alternative with a different bias profile (can over-credit overfit
  features PFI would correctly zero out)
- [[shapley-values]] — the underlying game-theoretic attribution SHAP importance draws on
- [[feature-importance-methods]] — comparison page: PFI vs LOFO vs SHAP importance
