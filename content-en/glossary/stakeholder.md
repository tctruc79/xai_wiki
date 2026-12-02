---
title: Stakeholder (interpretability audiences)
category: glossary
chapter: 3, 4
status: fleshed-out
tags: [glossary, motivation, audience]
updated: 2026-12-02
---


# Stakeholder

Source: Ch. 3 of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch03)), with a mention in Ch. 4 ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch04))

The people around an ML system who want some justification of the model or its predictions. Different
stakeholders look at the same prediction and ask different "why" questions, so "a good explanation" is not one
fixed target.

## The typology (Tomsett et al. 2018, cited in Ch. 3)

| Role | Who | Typical question |
|---|---|---|
| **Creators** | build the system, train the model | Is the model right? Where does it fail? |
| **Operators** | interact with the system directly | Can I rely on this output? |
| **Executors** | make decisions based on the outputs | Why this forecast, and how sure is it? |
| **Decision subjects** | are affected by the decisions | Why me, and what can I change? |
| **Auditors** | audit and investigate the system | Is it compliant, fair, safe? |
| **Data subjects** | people whose data the model is trained on | How is my data used? |

The questions in the last column are this wiki's illustration, not a list from the book.

The book's own example comes from a water-supply forecasting competition: the deliverable included reports
explaining the forecasts to hydrologists and officials — **executors** — who needed to trust and act on the
numbers.

## Why it matters for method choice

- [[goals-of-interpretability]] (Ch. 3) places stakeholders under the goal *justify model and predictions*,
  next to the other two goals (improve the model, discover insights). In practice creators lean toward
  improving the model, while executors and decision subjects mostly need justification.
- [[methods-overview]] (Ch. 4) notes that global methods give stakeholders the broad strokes (which features
  matter), while local methods and interpretable models justify individual predictions.
- A decision subject's need is [[recourse]], which points to [[counterfactual-explanations]]; a creator's
  debugging need points to global tools like [[permutation-feature-importance]] or
  [[partial-dependence-plot]]; an auditor may need both.
- [[interpretability]] (Ch. 2) adds that explanations are social: what counts as satisfying depends on the
  audience's prior knowledge.

[[story-time]] (Ch. 33) dramatizes the cost of ignoring this: in "Trust Fall", the person scored by the system
is a decision subject with no explanation and no recourse at all.

## Related
- [[goals-of-interpretability]]
- [[interpretability]]
- [[methods-overview]]
- [[recourse]]
- [[story-time]]
- [[method-map]] — question → method lookup
