---
title: Recourse
category: glossary
chapter: 3, 15
status: fleshed-out
tags: [glossary, actionability, counterfactual]
updated: 2026-12-02
---


# Recourse

Source: Ch. 3 and 15 of the book ([raw Ch. 3](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch03), [raw Ch. 15](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch15))

The ability of a person affected by a model's decision to **contest it and act on it**: to learn why the
decision was made and what they could change to get a different outcome. Recourse is the need of the
**decision subject** in the [[stakeholder]] typology — the rejected loan applicant, not the data scientist or
the auditor.

## In the book

- **[[goals-of-interpretability]] (Ch. 3)** — recourse appears under the goal *justify model and predictions*.
  The book's example: if a model rejects a loan application, contesting that rejection requires some
  justification of why the prediction was made. Without interpretability there is nothing to contest.
- **[[counterfactual-explanations]] (Ch. 15)** — the method most directly suited to recourse. "If you earned
  €10,000 more per year you would get the loan" is a concrete, checkable path, and the book calls
  counterfactuals useful for justification "especially recourse, since they are truthful and simple."

## What makes an explanation useful for recourse

Recourse puts constraints on an explanation that other goals don't:

- **Actionable features only.** Ch. 15's apartment example: allowing pets or insulating windows raises the
  predicted rent and can be done; adding 15 m² also would but can't. Age, past defaults or ethnicity are not
  levers. Counterfactual methods handle this by fixing immutable features or restricting the direction of
  change.
- **Few changes** — a short list of changes ([[sparsity]]) is a plan; a full re-specification of the person is
  not.
- **Plausible changes** — the suggested profile should be one that actually occurs in the data.
- **Several options** — because of the [[rashomon-effect]], there are usually multiple valid counterfactuals;
  offering a few lets the person choose the one that fits their situation.

Attribution methods ([[shap]], [[lime]]) and global rankings ([[permutation-feature-importance]]) answer "what
drove this prediction?" but not "what should I do?" A large attribution can sit on a feature the person can't
change. [[anchors]] gives the mirror-image information: which conditions keep the decision fixed.

## The limit

A counterfactual describes the *model*, not the world. Changing the real-world feature need not change the
real outcome, and a model update can invalidate a promised path. The "Trust Fall" vignette in [[story-time]]
(Ch. 33) shows the opposite extreme: a score that governs a person's life with no explanation and no way to
contest it.

## Related
- [[goals-of-interpretability]]
- [[stakeholder]]
- [[counterfactual-explanations]]
- [[anchors]]
- [[rashomon-effect]]
- [[story-time]]
- [[counterfactuals-vs-anchors]]
