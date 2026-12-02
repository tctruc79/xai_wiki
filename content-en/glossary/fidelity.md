---
title: Fidelity
category: glossary
chapter: 2, 14, 16, 25, 32
status: fleshed-out
tags: [glossary, evaluation, explanation-theory]
updated: 2026-12-02
---


# Fidelity

Source: Ch. 2, 14, 16, 25, 32 of the book ([raw Ch. 2](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch02), [raw Ch. 14](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch14), [raw Ch. 25](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch25), [raw Ch. 32](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch32))

How well an explanation approximates the predictions of the model it explains. Fidelity is about the
*model*, not the world: an explanation can be perfectly faithful to a model that is itself wrong about reality.
That is what separates fidelity from **accuracy** (how well the explanation predicts the real outcome) — Ch. 32
notes the two coincide only when the model is accurate and the explanation is faithful.

## Where it appears

- **[[interpretability]] (Ch. 2)** — fidelity is the ML name for the "truthfulness" of an explanation. The
  twist from the social-science literature: humans value truthfulness *less* than selectivity, contrast and
  social fit, so a faithful explanation is not automatically a good one.
- **[[evaluation]] (Ch. 32)** — fidelity is one of the listed properties of individual explanations, called one
  of the most important because an unfaithful explanation tells you nothing about the model. The chapter also
  distinguishes **local fidelity** (faithful only near one instance or subset) from global fidelity.
- **[[lime]] (Ch. 14)** — LIME optimizes *local* fidelity on perturbed samples around the instance and trades it
  against [[sparsity]]: choosing a smaller number of features $K$ makes the surrogate easier to read but less
  faithful. The user, not the method, has to pick that compromise.
- **[[anchors]] (Ch. 16)** — fidelity becomes a hard constraint: a rule is only returned if its precision
  (local fidelity) reaches the threshold $\tau$. This is why the book calls anchors "faithful by design."
- **[[surrogate-models]] (Ch. 25)** — global fidelity is measured directly with an $R^2$ between surrogate and
  black-box predictions. A high $R^2$ licenses interpreting the surrogate in place of the model; a low one
  means the surrogate describes something else.

## Pitfalls

- Fidelity is always relative to a data distribution. A surrogate can be faithful on the training data but not
  in regions the model is later applied to, and a local explanation's "neighborhood" (e.g. LIME's kernel width)
  silently defines where fidelity was checked.
- High fidelity does not mean the explanation is easy to understand — the trade-off with simplicity is the
  central tension of every surrogate method.
- Methods that only query the model (e.g. [[counterfactual-explanations]]) sidestep the question: a
  counterfactual is a real model prediction, so there is no approximation whose fidelity could be low.

## Related
- [[interpretability]]
- [[evaluation]]
- [[lime]]
- [[anchors]]
- [[surrogate-models]]
- [[sparsity]]
- [[black-box]]
- [[lime-vs-shap]]
