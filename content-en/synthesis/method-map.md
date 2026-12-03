---
title: Method Map
category: synthesis
status: fleshed-out
tags: [taxonomy, method-selection, overview, model-agnostic, model-specific]
updated: 2026-12-02
---


# Method Map

Synthesis page covering every method chapter of the book (Ch. 6–31). It builds on the taxonomy in
[[methods-overview]] (Ch. 4) and the three goals in [[goals-of-interpretability]] (Ch. 3), but its job is
different: Ch. 4 *defines* the categories, this page *places every method* on them and draws the lines between
methods, so you can answer "which method should I use, and what is it related to?" in one place.

Five views of the same 26 methods:

1. [Master table](#1-master-table) — every method on the same axes.
2. [Lineage](#2-lineage-how-methods-build-on-each-other) — which method is built from, fixes, or mirrors which.
3. [Question → method](#3-question--method) — start from what you want to know.
4. [Shared failure modes](#4-shared-failure-modes) — the same weak spots recur across families.
5. [Output shape](#5-what-the-explanation-looks-like) — what you actually get to look at.

---

## 1. Master table

**Axes.** *Design*: interpretable by design vs. post-hoc. *Agnostic*: does it need only inputs/outputs
([[black-box]] access)? *Scope*: one prediction (local) vs. the whole model (global).

### Interpretable by design (Ch. 6–11)

| Ch | Method | Scope | Read it as | Main caveat |
|---|---|---|---|---|
| 6 | [[linear-regression]] | global + local | weight = change in prediction per unit of feature, others fixed | linearity/additivity assumed; correlated features make weights unstable |
| 7 | [[logistic-regression]] | global + local | weight = multiplicative change in the **odds** | odds/log-odds are unintuitive; complete separation breaks fitting |
| 8 | [[glm-gam]] | global + local | link function + interactions + smooth (spline) terms | every fix adds terms and costs readability |
| 9 | [[decision-tree]] | global + local | path of splits from root to leaf | unstable to small data changes; step-function output |
| 10 | [[decision-rules]] | global + local | IF-THEN list or set (OneR, RIPPER, BRL) | awkward for linear relationships; rule overlap in sets |
| 11 | [[rulefit]] | global + local | tree-mined rules as features in a Lasso model | can still end up with many rules; overlapping rule importance |

### Local model-agnostic (Ch. 12–18)

| Ch | Method | Family | Read it as | Main caveat |
|---|---|---|---|---|
| 12 | [[ceteris-paribus]] | sensitivity | prediction curve when **one** feature of **one** instance varies | can extrapolate into impossible feature combinations |
| 13 | [[individual-conditional-expectation]] | sensitivity | many CP curves overlaid (one per instance) | overplotting; same extrapolation risk |
| 14 | [[lime]] | attribution (surrogate) | weights of a sparse model fit to perturbed neighbors | kernel width choice; explanations unstable across runs |
| 15 | [[counterfactual-explanations]] | contrastive example | smallest change that flips the prediction | many valid counterfactuals ([[rashomon-effect]]); must pick one |
| 16 | [[anchors]] | scoped rule | IF-THEN rule that keeps the prediction fixed, with precision + coverage | needs discretization and tuning; may find no high-coverage anchor |
| 17 | [[shapley-values]] | attribution (game theory) | fair share of (prediction − average prediction) per feature | expensive; result depends on background data; easy to misread as "effect of removing the feature" |
| 18 | [[shap]] | attribution + global plots | Shapley estimation (KernelSHAP, TreeSHAP) and aggregate plots | inherits Shapley caveats; estimator choice changes the answer |

### Global model-agnostic (Ch. 19–26)

| Ch | Method | Family | Read it as | Main caveat |
|---|---|---|---|---|
| 19 | [[partial-dependence-plot]] | feature effect | average prediction as one feature varies (average of ICE) | assumes independence; hides heterogeneous effects |
| 20 | [[accumulated-local-effects]] | feature effect | accumulated local prediction differences within intervals | interval choice; harder to explain to non-experts |
| 21 | [[feature-interaction]] | interaction strength | H-statistic: share of variance due to interaction | expensive; noisy estimates; no built-in significance test |
| 22 | [[functional-decomposition]] | theory | prediction = intercept + main effects + interactions | a framework more than a tool; decomposition is not unique without constraints |
| 23 | [[permutation-feature-importance]] | importance | loss increase after shuffling one feature | correlated features → extrapolation; result varies with the shuffle |
| 24 | [[lofo-importance]] | importance | loss increase after **retraining** without the feature | explains the learning algorithm, not the fitted model; correlated features share (hide) importance |
| 25 | [[surrogate-models]] | surrogate | interpretable model fit to the black box's predictions | conclusions are about the surrogate; check [[fidelity]] (R²) |
| 26 | [[prototypes-and-criticisms]] | example-based | representative instances + poorly represented ones (MMD-critic) | number of prototypes/criticisms chosen by hand |

### Model-specific: neural networks (Ch. 27–31)

| Ch | Method | Question | Main caveat |
|---|---|---|---|
| 27 | [[learned-features]] | what does a unit/channel respond to? (feature visualization, network dissection) | units are often not cleanly one concept; visualizations need interpretation |
| 28 | [[saliency-maps]] | which pixels mattered for this prediction? (gradients, Grad-CAM, …) | several methods fail sanity checks; can look plausible yet be unfaithful |
| 29 | [[detecting-concepts]] | does the network use a human concept? (TCAV, concept bottlenecks) | needs labelled concept examples; concept choice drives the answer |
| 30 | [[adversarial-examples]] | how can the prediction be flipped by tiny changes? | an attack/robustness lens, not an explanation by itself |
| 31 | [[influential-instances]] | which training points drove this prediction/model? | deletion diagnostics need retraining; influence functions approximate |

Note on Ch. 31: deletion diagnostics (retrain without one point) are model-agnostic; influence functions need
a differentiable model. The book files the chapter under neural networks, the map keeps that placement.

---

## 2. Lineage: how methods build on each other

Solid arrows = "is built from / generalizes"; dotted = "mirror image or close cousin".

```mermaid
graph LR
  LR[Linear regression] --> LOG[Logistic regression]
  LR --> GAM[GLM / GAM]
  DT[Decision tree] --> RF[RuleFit]
  DR[Decision rules] --> RF
  LR --> RF
  DR -.-> ANC[Anchors]

  CP[Ceteris paribus] --> ICE
  ICE -->|average| PDP
  PDP -->|fix correlation| ALE
  PDP --> H[H-statistic]
  FD[Functional decomposition] --> PDP
  FD --> ALE
  FD --> H

  SV[Shapley values] --> SHAP
  LIME -->|weighted regression trick| SHAP
  LR -.->|surrogate type| LIME
  LIME -.->|local vs global| SUR[Global surrogate]

  PFI[Permutation importance] -.->|shuffle vs retrain| LOFO
  SHAP -.->|SHAP importance| PFI

  CF[Counterfactuals] -.->|same search, opposite intent| ADV[Adversarial examples]
  PC[Prototypes & criticisms] -.->|data view vs training-effect view| INF[Influential instances]
  SHAP -.->|pixel attribution| SAL[Saliency maps]
  LF[Learned features] --> DC[Detecting concepts]
```

Five chains to remember:

- **Sensitivity chain.** [[ceteris-paribus]] (one instance, one feature) → overlay many = [[individual-conditional-expectation|ICE]]
  → average them = [[partial-dependence-plot|PDP]] → replace marginal averaging with local differences =
  [[accumulated-local-effects|ALE]]. Each step trades detail for summary, ALE trades back robustness to correlation.
- **Decomposition chain.** [[functional-decomposition]] is the theory that PDP, ALE and the
  [[feature-interaction|H-statistic]] are all estimating pieces of: main effects and interaction terms.
- **Attribution chain.** [[shapley-values]] give the definition (the [[shapley-axioms]]); [[shap]] gives fast
  estimators. KernelSHAP is literally LIME's weighted linear regression with a Shapley-derived kernel, which
  is why [[lime]] and SHAP belong side by side.
- **Surrogate pair.** [[lime]] is a local surrogate, [[surrogate-models]] is the global version. Both ask one
  question first: does the surrogate actually match the black box ([[fidelity]])?
- **Importance pair.** [[permutation-feature-importance|PFI]] breaks a feature in a fixed model;
  [[lofo-importance|LOFO]] removes it and retrains. They answer different questions and disagree most for
  correlated features.

Two "mirror" pairs that are easy to miss: [[counterfactual-explanations]] and [[adversarial-examples]] run the
same minimal-perturbation search (one to help a person, one to fool the model); [[prototypes-and-criticisms]]
and [[influential-instances]] are both example-based, but the first describes the data distribution, the second
measures what each training point did to the model.

---

## 3. Question → method

| I want to know… | Start with | Then check with |
|---|---|---|
| Which features matter most overall? | [[permutation-feature-importance]] | [[lofo-importance]], SHAP importance ([[shap]]) |
| How does feature X change the prediction on average? | [[accumulated-local-effects]] if features correlate, else [[partial-dependence-plot]] | [[individual-conditional-expectation]] for heterogeneity |
| Does the effect of X differ across instances? | [[individual-conditional-expectation]] | [[feature-interaction]] |
| Do two features interact, and how strongly? | [[feature-interaction]] (H-statistic) | 2D PDP/ALE, [[functional-decomposition]] |
| Why did the model predict *this* value for *this* case? | [[shap]] / [[shapley-values]] | [[lime]], [[ceteris-paribus]] |
| What would need to change to get a different outcome? | [[counterfactual-explanations]] | [[recourse]] constraints |
| Under what conditions is this prediction "locked in"? | [[anchors]] | [[decision-rules]] |
| Can I replace the black box with something readable? | [[surrogate-models]] | [[decision-tree]], [[rulefit]] |
| Can I avoid the black box altogether? | [[linear-regression]], [[glm-gam]], [[decision-rules]], [[rulefit]] | compare accuracy against the black box |
| What do typical vs. unusual data points look like? | [[prototypes-and-criticisms]] | [[influential-instances]] |
| Which training points drove a prediction or the model? | [[influential-instances]] | |
| What has a neural network learned internally? | [[learned-features]] | [[detecting-concepts]] |
| Which pixels mattered for an image prediction? | [[saliency-maps]] | sanity checks; [[shap]] for images |
| How robust is the model to tiny manipulations? | [[adversarial-examples]] | |

**By goal** ([[goals-of-interpretability]]): to *justify* a high-stakes decision, prefer by-design models or
methods with no extra approximation layer ([[ceteris-paribus]], [[counterfactual-explanations]]); to *improve*
a model, global methods ([[permutation-feature-importance]], [[lofo-importance]], [[accumulated-local-effects]])
plus local looks at the worst errors; to *discover* something about the world, any method only helps if the
model is good and you can argue its structure reflects the data (see [[rashomon-effect]]).

---

## 4. Shared failure modes

The same few weak spots recur across chapters. Knowing them once saves rediscovering them per method.

| Failure mode | Methods exposed | Mitigation in the book |
|---|---|---|
| **Correlated features → unrealistic data points** (extrapolation) | [[partial-dependence-plot]], [[individual-conditional-expectation]], [[ceteris-paribus]], [[permutation-feature-importance]], marginal [[shapley-values]]/[[shap]], [[lime]] sampling | [[accumulated-local-effects]], conditional variants, [[lofo-importance]] |
| **Averages hide heterogeneity** | [[partial-dependence-plot]], global importance scores | [[individual-conditional-expectation]], [[feature-interaction]], group-wise/regional versions |
| **Reference/baseline choice changes the answer** | [[shapley-values]], [[shap]], [[lime]], [[saliency-maps]] | state the background data explicitly; compare baselines |
| **Instability / randomness** | [[lime]], [[permutation-feature-importance]], [[decision-tree]], [[feature-interaction]] | repeat and report spread |
| **Explanation ≠ model** (approximation layer) | [[lime]], [[surrogate-models]], [[shap]] estimators, [[saliency-maps]] | measure [[fidelity]]; sanity checks |
| **Many equally valid answers** | [[counterfactual-explanations]], equally good models ([[rashomon-effect]]) | report several; pick by plausibility/[[sparsity]] |
| **Readability decays with size** | [[decision-tree]] depth, [[decision-rules]] count, [[rulefit]], [[glm-gam]] terms | [[sparsity]] constraints, Lasso, short-list priors |

---

## 5. What the explanation looks like

| Output shape | Methods |
|---|---|
| One number per feature | [[linear-regression]] weights, [[logistic-regression]] odds ratios, [[shapley-values]], [[shap]], [[lime]], [[permutation-feature-importance]], [[lofo-importance]], H-statistic ([[feature-interaction]]) |
| Curve per feature | [[ceteris-paribus]], [[individual-conditional-expectation]], [[partial-dependence-plot]], [[accumulated-local-effects]], GAM smooth terms ([[glm-gam]]) |
| Rule(s) | [[decision-tree]] paths, [[decision-rules]], [[rulefit]], [[anchors]] |
| Data point(s) | [[counterfactual-explanations]], [[prototypes-and-criticisms]], [[influential-instances]], [[adversarial-examples]] |
| A whole simpler model | [[surrogate-models]], [[lime]] (locally) |
| Image / heatmap | [[saliency-maps]], [[learned-features]] |
| Concept score | [[detecting-concepts]] |

Ch. 2's properties of a good explanation ([[interpretability]]) favor short, contrastive outputs. That is why
rules, counterfactuals and a handful of feature numbers tend to land better with non-technical
[[stakeholder|stakeholders]] than curves or heatmaps.

---

## Related
- [[methods-overview]] — the Ch. 4 taxonomy this map fills in
- [[goals-of-interpretability]] — the improve/justify/discover filter used in §3
- [[evaluation]] — how to judge whether a chosen method's explanation is any good
- [[interpretability]] — what makes an explanation human-friendly (§5)
- [[black-box]], [[fidelity]], [[rashomon-effect]] — the cross-cutting terms the map relies on
- [[lime-vs-shap]], [[pdp-ice-ale]], [[feature-importance-methods]], [[counterfactuals-vs-anchors]] — comparison pages for the closest method pairs on this map
- [[about-the-book]] — the book's own scope/structure description that this map fills in with method detail
