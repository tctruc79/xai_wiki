---
title: Recourse
category: glossary
status: seed
tags: [glossary, actionability, counterfactual]
updated: 2026-07-23
---


# Recourse

The practical answer to "what would I need to change to get a different outcome?" — not just an explanation
of *why* a decision was made, but an actionable path to a better one. Recourse is the [[stakeholder]] need
specific to the **decision subject** (the person the prediction was made *about*, e.g. a rejected loan
applicant), as distinct from a model creator's or auditor's needs.

Introduced in [[goals-of-interpretability]] (Ch. 3) as one of the concrete goals interpretability can serve.
[[counterfactual-explanations]] is the method most directly built for this: "change your income by $X and
your credit-card count by $Y" is recourse in a way that a feature-importance ranking (e.g. [[shap]] or
[[permutation-feature-importance]]) is not — importance rankings explain the model's overall behavior, but
don't tell an individual what to *do*. [[story-time]] (Ch. 33) dramatizes what happens when recourse is
promised but not actually deliverable — a system that explains a rejection without offering any real path to
approval.

## Related
- [[goals-of-interpretability]]
- [[stakeholder]]
- [[counterfactual-explanations]]
- [[story-time]]
