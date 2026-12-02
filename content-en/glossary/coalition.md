---
title: Coalition
category: glossary
chapter: 17, 18
status: fleshed-out
tags: [glossary, game-theory, feature-attribution]
updated: 2026-12-02
---


# Coalition

Source: Ch. 17 and 18 of the book ([raw Ch. 17](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch17), [raw Ch. 18](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch18))

Game-theory vocabulary borrowed directly into feature attribution: a **coalition** is any subset of the
features (in the original game-theoretic setting, any subset of *players*) treated as "present," with every
feature outside the subset treated as "absent." For $M$ features there are $2^M$ possible coalitions, from
the empty set (no features present) to the full set (all features present).

## How the book uses it

The Ch. 17 framing: each feature value of the instance is a player, the prediction is the payout, and the
question is how to split the payout fairly. A feature's **marginal contribution** to one coalition is the
change in prediction when that feature joins it. The Shapley value of the feature is the weighted average of
its marginal contributions over *every* coalition of the other features — not just one. The apartment example
makes this concrete: to value `cat-banned`, the book lists all 8 coalitions of the other three feature values
(`{}`, `{park-nearby}`, `{area-50}`, …, `{park-nearby, area-50, floor-2nd}`) and evaluates the prediction with
and without `cat-banned` added to each.

"Absent" features are not deleted from the model input — a model can't take a row with holes in it. They are
**simulated** by replacing their values with values from a randomly drawn instance of the data (marginal
sampling), and averaging over many such draws. That replacement step is where the correlated-feature problem
enters: if the donor values clash with the present ones, the model is queried on unrealistic data points (see
[[shapley-values]], [[permutation-feature-importance]]).

## Coalition vectors in SHAP

[[shap]] (Ch. 18) writes a coalition as a binary **coalition vector** $\mathbf{z}' \in \{0,1\}^M$ — 1 means
present, 0 means absent — and maps it back to a real input with $h_\mathbf{x}(\mathbf{z}')$. This is what lets
SHAP write the explanation as an additive model over the coalition vector, $g(\mathbf{z}') = \phi_0 +
\sum_j \phi_j z_j'$, which is the same functional form as [[lime]]'s surrogate. KernelSHAP samples coalition
vectors and weights them with the SHAP kernel, which favors very small and very large coalitions; the
permutation estimator instead builds coalitions incrementally along random feature orderings.

## Why the count matters

Because the number of coalitions grows as $2^M$, exact computation is only feasible for a handful of features.
Every practical estimator — Monte Carlo sampling in Ch. 17, KernelSHAP, the permutation method, TreeSHAP in
Ch. 18 — is a strategy for avoiding a full enumeration of coalitions.

## Related
- [[shapley-values]]
- [[shap]]
- [[shapley-axioms]] — the fairness properties defined over coalitions
- [[lime]] — the surrogate whose additive form SHAP's coalition vectors reproduce
- [[functional-decomposition]] — decomposes a prediction over feature subsets in a similar spirit
- [[lime-vs-shap]]
