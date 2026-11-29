---
title: Coalition
category: glossary
status: seed
tags: [glossary, game-theory]
updated: 2026-07-23
---


# Coalition

Game-theory vocabulary borrowed directly into feature attribution: a **coalition** is any subset of the
features (in the original game-theoretic setting, any subset of *players*) treated as "present," with every
feature outside the subset treated as "absent." For $M$ features there are $2^M$ possible coalitions, from
the empty set (no features present) to the full set (all features present).

Central to how [[shapley-values]] are defined: a feature's Shapley value averages its **marginal
contribution** — how much the prediction changes when that feature is added — across *every possible
coalition* of the other features, not just one. "Absent" features in a coalition aren't dropped from the
model input; they're simulated by sampling a donor instance's values for them (see [[shapley-values]] for the
mechanics).

[[shap]] reuses the same idea under the name **coalition vector** ($\mathbf{z}' \in \{0,1\}^M$, the "simplified
features") — a 1 means present, a 0 means absent — and builds its entire additive-attribution framing directly
on top of it.

## Related
- [[shapley-values]]
- [[shap]]
- [[shapley-axioms]]
