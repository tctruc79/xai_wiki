---
title: Sparsity
category: glossary
status: seed
tags: [glossary, simplicity, lasso, explanation-theory]
updated: 2026-07-23
---


# Sparsity

Using as few non-zero terms as possible — few active coefficients in a model, few rules in a rule list, few
changed features in an explanation. Sparsity is the recurring mechanism by which very different parts of the
book pursue the same goal: **fewer things for a human to hold in their head**, which is exactly what
[[interpretability]] flags as "selected" explanations (1-3 causes, not the full causal chain).

Where it shows up, each with a different mechanism:

- **[[linear-regression]]**: the **Lasso** ($L_1$) penalty drives most coefficients to exactly zero — the
  same mechanism [[rulefit]] reuses to prune hundreds of candidate rules down to a short list.
- **[[decision-rules]]**: a sparsity *prior* over list/rule length (Bayesian Rule Lists) plays the same role
  as Lasso, just in a Bayesian rather than penalized-likelihood framing.
- **[[counterfactual-explanations]]**: sparsity is one of Wachter et al.'s explicit optimization criteria —
  change as few features as possible ($L_0$ norm on the diff) so the counterfactual reads like a short,
  actionable recipe rather than a full re-specification of the instance.
- **[[lime]]**: sparsity (via a small number of surrogate-model features) trades off directly against
  [[fidelity]] — LIME has no formal guarantee on this trade-off, unlike [[shapley-values]]' axiomatic
  completeness (see [[shapley-axioms]]).

## Related
- [[interpretability]]
- [[fidelity]]
- [[linear-regression]]
- [[rulefit]]
- [[counterfactual-explanations]]
