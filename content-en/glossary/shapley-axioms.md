---
title: Shapley Axioms
category: glossary
chapter: 17, 18
status: fleshed-out
tags: [glossary, game-theory, feature-attribution]
updated: 2026-12-02
---


# Shapley Axioms

Source: Ch. 17 and 18 of the book ([raw Ch. 17](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch17), [raw Ch. 18](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch18))

The four properties that together define a "fair payout" in cooperative game theory. The Shapley value is the
**only** attribution method that satisfies all four, which is why the book calls it the only explanation method
with a solid theory. Introduced in [[shapley-values]] (Ch. 17); "game" = the model's prediction for one
instance, "players" = the instance's feature values, "payout" = prediction minus average prediction.

## The four axioms

| Axiom | Statement | What it buys you |
|---|---|---|
| **Efficiency** | the contributions of all features sum to $\hat{f}(\mathbf{x}) - \mathbb{E}[\hat{f}(X)]$ | the prediction gap is fully distributed; nothing left over or double-counted |
| **Symmetry** | if features $j$ and $k$ add the same value to every [[coalition]], they get the same Shapley value | no arbitrary favoritism between interchangeable features |
| **Dummy** | a feature that never changes the prediction, in any coalition, gets 0 | irrelevant features are not credited |
| **Additivity** | for a combined game $val + val^+$, the Shapley values add: $\phi_j + \phi_j^+$ | ensembles decompose: compute per tree, then average for a random forest |

Additivity is the one with the most practical punch: it is what lets TreeSHAP compute values tree by tree and
combine them the way the ensemble combines predictions ([[shap]]).

## SHAP's version of the properties

Lundberg & Lee (2017) state three properties for additive feature attribution, which the book maps back to the
four axioms in Ch. 18:

- **Local accuracy** — Efficiency under another name, written with the coalition vector: with
  $\phi_0 = \mathbb{E}[\hat{f}(X)]$ and all $z_j' = 1$, the attributions sum to the prediction.
- **Missingness** — a feature that is absent from the coalition ($z_j' = 0$) gets attribution 0. Not a
  Shapley axiom; it only matters for features that are constant/missing in the simplified input.
- **Consistency** — if the model changes so that a feature's marginal contribution grows or stays the same in
  every coalition, its attribution must not decrease. Linearity (Additivity), Dummy and Symmetry follow from it.

## What the axioms do *not* guarantee

- They define a fair split of **the prediction relative to a reference dataset**, not an effect on the outcome
  in the world, and not "the prediction if the feature were removed" (common misreadings listed in
  [[shapley-values]]).
- They say nothing about which **value function** is used. Marginal and conditional sampling of absent
  features satisfy the same axioms yet give different numbers; path-dependent TreeSHAP can give non-zero values
  to features the model doesn't use when they are correlated with ones it does ([[shap]]).
- They don't produce [[sparsity]]: every feature gets a value.

## Contrast with other attribution methods

- **[[lime]]** has the same additive output form but none of these guarantees: its weights need not sum to the
  prediction gap, and nothing ties symmetric features together. The book's verdict in Ch. 17: LIME assumes the
  model behaves linearly near the instance, with no theory for why that should hold. See [[lime-vs-shap]].
- **Path-attribution methods** in [[saliency-maps]] (Ch. 28) compare an image to a baseline (e.g. an all-gray
  image) and divide the difference between actual and baseline prediction among the pixels — the Efficiency idea
  carried over to neural networks, with a baseline image in place of the reference dataset. The book calls such methods "complete" when the
  relevance scores sum exactly to that difference; Integrated Gradients and SHAP are its examples.

## Related
- [[shapley-values]]
- [[shap]]
- [[coalition]]
- [[lime]]
- [[saliency-maps]]
- [[lime-vs-shap]]
- [[feature-importance-methods]]
