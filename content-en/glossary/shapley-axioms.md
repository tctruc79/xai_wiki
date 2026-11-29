---
title: Shapley Axioms
category: glossary
status: seed
tags: [glossary, game-theory, feature-attribution]
updated: 2026-07-23
---


# Shapley Axioms

The four game-theoretic properties that uniquely pin down the Shapley value as *the* fair way to split a
prediction's total value among features (originally: split a game's payout among players). Introduced in
[[shapley-values]] (Ch. 17):

- **Efficiency**: the per-feature contributions sum exactly to the gap between the prediction and the
  average prediction — nothing left over, nothing double-counted.
- **Symmetry**: two features that contribute identically to every possible coalition get identical values.
- **Dummy**: a feature that never changes the prediction, in any coalition, gets a value of exactly 0.
- **Additivity**: values combine cleanly across ensembled models (e.g., average a random forest's per-tree
  Shapley values to get the forest's).

This axiomatic grounding is *the* thing that distinguishes [[shapley-values]] / [[shap]] from other additive
attribution methods:

- **[[shap]]** renames Efficiency "local accuracy" and explicitly adds two more desiderata (Missingness,
  Consistency) on top of the four axioms.
- **[[lime]]** produces superficially similar per-feature numbers (weights of a local linear surrogate) but
  carries *no* such guarantee — LIME's attributions don't provably sum to anything, don't treat symmetric
  features symmetrically, and can assign non-zero weight to a truly irrelevant feature. This is the single
  most important theoretical contrast between the two local-explanation families.
- Some neural-network attribution methods (e.g. Integrated Gradients, mentioned in [[saliency-maps]]) are
  explicitly designed to be "complete" in the same Efficiency sense — attributions sum exactly to the
  prediction gap — showing the axioms' influence outside of game-theoretic methods proper.

## Related
- [[shapley-values]]
- [[shap]]
- [[lime]]
- [[saliency-maps]]
