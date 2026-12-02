---
title: Sparsity
category: glossary
chapter: 2, 6, 10, 11, 14, 15
status: fleshed-out
tags: [glossary, simplicity, lasso, explanation-theory]
updated: 2026-12-02
---


# Sparsity

Source: Ch. 6, 10, 14, 15 of the book ([raw Ch. 6](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch06), [raw Ch. 10](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch10), [raw Ch. 14](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch14), [raw Ch. 15](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch15))

Using as few non-zero terms as possible — few active coefficients in a model, few rules in a rule list, few
changed features in an explanation. Very different parts of the book use it for the same goal: **fewer things
for a human to hold in their head**. That links it to the "selected" property of good explanations in
[[interpretability]] (Ch. 2): people prefer one to three causes, not the full causal chain.

## Where it shows up, and how it is achieved

| Where | Mechanism |
|---|---|
| [[linear-regression]] (Ch. 6) | **Lasso** ($L_1$ penalty) shrinks weights and sets many to exactly zero; forward/backward selection as alternatives |
| [[glm-gam]] (Ch. 8) | names a lack of sparseness (many features used) as the first of three sources of model opacity, next to non-linearity and interactions |
| [[decision-rules]] (Ch. 10) | "Sparsity is king": fewer and shorter rules; Bayesian Rule Lists put a prior that favors short lists with short conditions |
| [[rulefit]] (Ch. 11) | Lasso prunes hundreds of candidate rules from a tree ensemble down to a short list |
| [[decision-tree]] (Ch. 9) | depth limits keep the number of leaves (and rules) small |
| [[lime]] (Ch. 14) | the user fixes $K$, the number of features in the local surrogate |
| [[counterfactual-explanations]] (Ch. 15) | penalize the number of changed features, so the counterfactual reads like a short recipe |
| [[partial-dependence-plot]] (Ch. 19) | a model with fewer interactions and sparser effects makes PDPs easier and safer to read |

## The trade-offs

- **Sparsity vs. performance.** For models, fewer terms usually cost some accuracy; Ch. 10 states the trade-off
  explicitly for rules.
- **Sparsity vs. [[fidelity]].** For explanations, fewer terms mean a less faithful approximation. LIME leaves
  the choice of $K$ to the user — the book calls this "the compromise between fidelity and sparsity" that the
  user always has to make.
- **Shapley values are not sparse.** [[shapley-values]] use all the features, and Ch. 17 calls them the wrong
  method if you want selective explanations, pointing to LIME or to [[shap]]. In Ch. 18, adding an $L_1$
  penalty to KernelSHAP gives sparse explanations, though Molnar doubts the result is still a valid Shapley
  value (see [[shapley-axioms]]).
- **Correlated features.** Lasso tends to keep one of a group of correlated features and drop the rest, so a
  zero weight doesn't mean the dropped feature is unrelated to the outcome.

## Related
- [[interpretability]]
- [[fidelity]]
- [[linear-regression]]
- [[decision-rules]]
- [[rulefit]]
- [[lime]]
- [[counterfactual-explanations]]
- [[shapley-axioms]]
