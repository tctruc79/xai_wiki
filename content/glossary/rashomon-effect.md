---
title: Rashomon Effect
category: glossary
status: seed
tags: [glossary, model-multiplicity, evaluation]
updated: 2026-07-23
---


# Rashomon Effect

Named after Kurosawa's 1950 film (four incompatible eyewitness accounts of the same event): when multiple
models achieve near-identical predictive performance but disagree — sometimes sharply — on *which* features
drove those predictions, or on what the "right" counterfactual change would be. Model performance alone
doesn't pin down a unique explanation; there can be a whole "Rashomon set" of equally-good, differently-reasoned
models.

Introduced in [[methods-overview]] (Ch. 4) as a structural limit on interpretability itself — no single
explanation method can resolve it, because the ambiguity lives in the *model selection process*, not in any
one model's explanation. Two concrete places it bites:

- **[[counterfactual-explanations]]**: for the same instance, wildly different minimal changes can flip the
  prediction (e.g. pay off a credit card *or* relocate cities) — the Rashomon effect applied to explanations
  of a single model, not just across models.
- **[[evaluation]]** (Ch. 32) revisits it as a **consistency** question when scoring explanation methods:
  if you can't even get consistent explanations from equally-good models, what does "consistent" mean for
  a single explanation method?

## Related
- [[methods-overview]]
- [[evaluation]]
- [[counterfactual-explanations]]
