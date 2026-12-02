---
title: LIME vs SHAP
category: comparisons
status: fleshed-out
tags: [comparison, local-agnostic, feature-attribution, surrogate, game-theory]
updated: 2026-12-02
---


# LIME vs SHAP

Sources: Ch. 14, 17, 18 of the book ([raw Ch. 14](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch14), [raw Ch. 17](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch17), [raw Ch. 18](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch18))

The two most used local, model-agnostic attribution methods. Both answer "how much did each feature push
*this* prediction?" with one number per feature, and both can be written as the same additive model over a
binary "present/absent" vector. They differ in what that number is supposed to mean and in what is guaranteed
about it.

## At a glance

| | [[lime]] (Ch. 14) | [[shap]] / [[shapley-values]] (Ch. 17–18) |
|---|---|---|
| What the numbers are | coefficients of a weighted, sparse local surrogate | Shapley values: fair shares of prediction minus average prediction |
| Theory | none for why a local linear fit should be right | four [[shapley-axioms]]; the unique solution satisfying them |
| Sum of attributions | no constraint | equals $\hat{f}(\mathbf{x}) - \mathbb{E}[\hat{f}(X)]$ (Efficiency / local accuracy) |
| Reference point | the perturbation neighborhood defined by a kernel width | a background dataset (the "average prediction") |
| Sample weighting | by proximity to $\mathbf{x}$ (closer = heavier) | SHAP kernel by [[coalition]] size (very small and very large coalitions heaviest) |
| [[sparsity]] | built in: user fixes $K$ features | all features get a value; $L_1$ variant possible but no longer clearly a Shapley value |
| Stability | known to vary between runs and between close instances | stable given enough samples; exact for trees (TreeSHAP) |
| Data types | tabular, text, images (superpixels) | any, but mostly used on tabular data |
| Cost | one surrogate fit per instance | KernelSHAP slow; TreeSHAP fast for tree ensembles; permutation estimator model-agnostic |
| Global use | not designed for it | yes: importance, summary, dependence, interaction plots from the same values |

## One framework, two weighting rules

The book's key observation (Ch. 18) is that KernelSHAP *is* LIME with specific choices: sample coalition
vectors, map them to inputs, fit a weighted linear model, read off the coefficients. With LIME's proximity
kernel you get LIME; with the SHAP kernel you get Shapley values exactly. So the difference is not the
machinery but the weighting — and the SHAP weighting is the one derived from a fairness proof, while LIME's
kernel width is an arbitrary choice that can flip the sign of an explanation (Ch. 14).

## Shared weaknesses

- **Correlated features.** LIME samples each feature independently; KernelSHAP and the permutation estimator
  replace absent features with values from the marginal distribution. Both query the model on unrealistic
  points when features are correlated.
- **Manipulable.** Slack et al. (2020), cited in both chapters, build models that hide their bias from LIME and
  SHAP by detecting the off-distribution samples these methods generate.
- **Not causal, not "the effect of removing the feature".** Both describe the model's behavior around one
  instance relative to some reference, not what would happen in the world or after retraining.

## When to use which

| Situation | Prefer | Why |
|---|---|---|
| Need numbers that add up and can be defended (audit, regulation) | SHAP | Efficiency and the axioms give a definition of "fair" |
| Need a short explanation for a lay audience | LIME (or sparse SHAP) | selective explanations with few features; Ch. 17 itself recommends LIME here |
| Tree ensemble (XGBoost, random forest) | SHAP (TreeSHAP) | fast and exact |
| Text or image classifier, quick look | LIME | natural perturbations (word removal, superpixels) |
| Want local *and* global views that agree | SHAP | global plots are aggregates of the same Shapley values |
| Need a rule with a validity scope instead of weights | neither — [[anchors]] | see [[counterfactuals-vs-anchors]] |

## Pitfalls checklist

- Run LIME several times and with several kernel widths; if the explanation changes, don't report one run.
- State the SHAP background dataset: Shapley values are contrasts against it, and change when it changes.
- With path-dependent TreeSHAP, correlated but unused features can get non-zero values (Ch. 18).
- An attribution says what drove a prediction, not what to change — for that, see [[recourse]].

## Related
- [[lime]]
- [[shap]]
- [[shapley-values]]
- [[shapley-axioms]]
- [[coalition]]
- [[fidelity]]
- [[sparsity]]
- [[anchors]]
- [[surrogate-models]]
- [[feature-importance-methods]]
- [[method-map]]
