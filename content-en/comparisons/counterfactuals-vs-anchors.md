---
title: Counterfactuals vs Anchors (and LIME)
category: comparisons
status: fleshed-out
tags: [comparison, local-agnostic, rules, counterfactual, recourse]
updated: 2026-12-02
---


# Counterfactuals vs Anchors (and LIME)

Sources: Ch. 14, 15, 16 of the book ([raw Ch. 14](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch14), [raw Ch. 15](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch15), [raw Ch. 16](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch16))

Two local explanations that don't produce feature weights. Ch. 15 calls anchors "the opposite of
counterfactuals", and the pairing is exact:

- a **counterfactual** says *what minimal change would flip the prediction* — the edge of the current decision;
- an **anchor** says *which conditions are enough to keep the prediction* — the region where nothing else
  matters.

[[lime]] sits beside both as the third classic local answer, explaining the prediction with weights instead of
a boundary or a region.

## At a glance

| | [[counterfactual-explanations]] (Ch. 15) | [[anchors]] (Ch. 16) | [[lime]] (Ch. 14) |
|---|---|---|---|
| Output | one or more alternative instances ("if income were €10,000 higher → approved") | IF-THEN rule with precision and coverage | weights of a local linear surrogate |
| Question answered | what would have to change? | what is enough for this outcome? | how much did each feature push the prediction? |
| Explanation is | a real model prediction on a new point | a rule checked against model predictions | an approximation of the model |
| Faithfulness | exact (no surrogate) | guaranteed by a precision threshold $\tau$ | depends on kernel width; no guarantee |
| Scope | one instance, one flip | stated by coverage: which other instances the rule covers | an implicit neighborhood |
| Multiplicity | many valid answers ([[rashomon-effect]]) | different rules possible depending on search settings | one answer per run, but unstable across runs |
| Search | optimization (Wachter et al. loss; multi-objective search by Dandl et al. with NSGA-II; Growing Spheres) | beam search with multi-armed bandits (KL-LUCB) | weighted regression on perturbed samples |
| Model task | classification and regression (desired value or threshold) | classification | classification and regression |
| Data | tabular mostly | tabular is the natural case; other domains need their own perturbation function, and coverage is unclear for images | tabular, text, images |
| Main audience | decision subjects ([[recourse]]) | users who need a checkable rule | data scientists |

## What makes each one good

**Counterfactuals** (Ch. 15) are judged on four criteria: they must produce the desired prediction, stay close
to the original instance, change few features ([[sparsity]]), and have likely feature values. The Wachter
method optimizes only the first two; the multi-objective method by Dandl et al. covers all four and returns a
diverse set. They are contrastive and selective — the two properties [[interpretability]] (Ch. 2) puts at the
top of human-friendly explanations.

**Anchors** (Ch. 16) are judged on **precision** (how often the prediction stays the same when the rule holds)
and **coverage** (how much of the perturbation space the rule applies to). Requiring precision ≥ τ makes them
"faithful by design"; coverage tells you how far the rule can be reused, which is what LIME's weights lack.

## When to use which

| Situation | Use |
|---|---|
| A person needs to know how to get a different outcome | counterfactuals |
| Explain a rejection without revealing the model | counterfactuals (only predictions are needed) |
| Give a rule that operators can check against new cases | anchors |
| Test robustness: which features can vary without effect? | anchors |
| Quick per-feature picture, including text and images | LIME (or SHAP, see [[lime-vs-shap]]) |
| Regression target | counterfactuals with a desired value or threshold, or LIME/SHAP |

## Pitfalls

- **Counterfactuals:** many equally valid answers — decide up front how many to report and how to pick; restrict
  to features the person can actually change; a counterfactual describes the model, not the world.
- **Anchors:** need discretized features and a sensible perturbation distribution; many model calls; inherits
  class imbalance from the perturbation space; precision and coverage depend on that distribution.
- **Both:** probe the model with synthetic points, so the choice of what counts as "realistic" shapes the
  answer.
- **LIME:** neighborhood (kernel width) is arbitrary and can flip conclusions; don't use it as a stand-in for
  either of the above.

## Related
- [[counterfactual-explanations]]
- [[anchors]]
- [[lime]]
- [[recourse]]
- [[rashomon-effect]]
- [[sparsity]]
- [[fidelity]]
- [[stakeholder]]
- [[decision-rules]] — the global, interpretable-model version of IF-THEN rules
- [[lime-vs-shap]]
- [[method-map]]
