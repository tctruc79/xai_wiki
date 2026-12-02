---
title: Feature Importance Methods (PFI vs LOFO vs SHAP importance)
category: comparisons
status: fleshed-out
tags: [comparison, global-agnostic, feature-importance, correlation]
updated: 2026-12-02
---


# Feature Importance Methods: PFI vs LOFO vs SHAP Importance

Sources: Ch. 18, 19, 23, 24 of the book ([raw Ch. 18](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch18), [raw Ch. 23](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch23), [raw Ch. 24](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch24))

"Which features matter most?" sounds like one question, but the book offers several measures that define
*matter* differently. Picking one is picking a definition.

## Three definitions of "important"

| | [[permutation-feature-importance]] (PFI, Ch. 23) | [[lofo-importance]] (LOFO, Ch. 24) | SHAP importance ([[shap]], Ch. 18) |
|---|---|---|---|
| Question answered | how much does the *fitted model's* error grow if this feature's information is destroyed? | how much worse does a model *trained without* this feature perform? | how large are this feature's attributions to the predictions, on average? |
| Mechanism | shuffle the column, re-predict | drop the column, **retrain**, re-evaluate | mean absolute Shapley value over instances |
| Based on | loss (needs true labels) | loss (needs true labels) | model output only (no labels needed) |
| Retraining | no | yes, once per feature | no |
| Interprets | this model | the learner as much as the model | this model |
| Sign | ≥ 0 in expectation (can be slightly negative by chance) | can be clearly negative (dropping helps) | always ≥ 0 (absolute values) |
| Correlated features | marginal PFI creates unrealistic rows; importance is split between correlated features | near-duplicates get ≈ 0, since the others cover for them | marginal sampling creates unrealistic rows; credit is shared |
| Overfitting | on test data, a feature used only for overfitting gets ≈ 0 | likewise, measured on test data | can show an effect for features used for overfitting |
| Cost | $p$ passes of predictions (repeat for stability) | $p$ full retrains | expensive with KernelSHAP; cheap with TreeSHAP |
| Extras | conditional / subgroup variants | LTFO for pairs, sequential selection | same values feed summary, dependence and interaction plots |

[[partial-dependence-plot]]-based importance (Ch. 19) is a fourth option: the spread of the PDP curve. It
measures only the main effect and misses features that act purely through interactions.

## Marginal vs. conditional: the real fault line

Correlation changes the meaning of every measure:

- **Marginal** PFI and SHAP ask how much the model *uses* the feature's information, even if the same
  information is also present in a correlated feature.
- **Conditional** PFI and LOFO ask how much the feature adds *beyond* what the others already carry. A
  heavily used feature can score near zero if a correlated twin exists.

The book's examples make the pitfall concrete: in a rain model, adding a 9 a.m. temperature next to the 8 a.m.
one pushes both down the PFI ranking (Ch. 23); in LOFO a duplicated temperature column gets importance near zero (Ch. 24). Neither
model got worse — the ranking changed because the definition interacts with correlation.

## When to use which

| Goal | Prefer | Reason |
|---|---|---|
| Audit a deployed model without retraining | PFI (on held-out data) | measures the fixed model; cheap |
| Feature selection for the next model | LOFO (sequential) | asks directly whether the model is better without the feature |
| Learn about the data, model is a means | PFI on test data, or LOFO | loss-based measures ignore overfit features |
| No labels available, or care about output sensitivity | SHAP importance | needs only predictions |
| Importance plus direction and shape of effects | SHAP summary plot | one chart: ranking, sign, spread |
| Correlated features | conditional/subgroup PFI, or report groups of features | avoids unrealistic rows and arbitrary splitting |

## Pitfalls checklist

- Compute loss-based importance on **data not used for training**; on training data PFI can flag features the
  model merely overfits on (Ch. 23).
- Repeat permutations (PFI) and retrains (LOFO) and show the spread — both are random.
- Check feature correlations before reading any ranking; consider grouped importance.
- Importance has no direction. Pair it with an effect plot ([[pdp-ice-ale]]) or SHAP dependence plots.
- With interactions, importances don't add up to the total performance drop; see [[feature-interaction]] and
  [[functional-decomposition]] for why.

## Related
- [[permutation-feature-importance]]
- [[lofo-importance]]
- [[shap]]
- [[shapley-values]]
- [[partial-dependence-plot]]
- [[feature-interaction]]
- [[functional-decomposition]]
- [[pdp-ice-ale]]
- [[lime-vs-shap]]
- [[method-map]]
