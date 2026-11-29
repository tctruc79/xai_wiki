---
title: Stakeholder (interpretability audiences)
category: glossary
status: seed
tags: [glossary, motivation, audience]
updated: 2026-07-23
---


# Stakeholder

Different people want different things from the same explanation — the book (via Tomsett et al.'s typology)
distinguishes roles like **creators**, **operators**, **executors**, **decision subjects**, and **auditors**,
each wanting a different kind and depth of justification. A data scientist debugging a model, a loan officer
using its output, and the applicant it rejected are not asking the same "why" question, even though they're
looking at the same prediction.

Introduced in [[goals-of-interpretability]] (Ch. 3) as the reason "a good explanation" isn't a single fixed
target: it's application- and audience-dependent, echoing [[interpretability]]'s point that "explanations are
social." [[story-time]] (Ch. 33) dramatizes the consequence directly — a case where no stakeholder in
Tomsett et al.'s typology actually gets the explanation they need, because the method was picked for technical
convenience rather than for a specific stakeholder's question.

Closely tied to **[[recourse]]**: recourse is specifically the *decision subject's* stakeholder need (what do
*I* change to get a different outcome), as opposed to a creator's or auditor's need (is the model correct /
compliant / debuggable).

## Related
- [[goals-of-interpretability]]
- [[interpretability]]
- [[story-time]]
- [[recourse]]
