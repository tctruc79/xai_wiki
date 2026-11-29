---
title: Fidelity
category: glossary
chapter: 2
status: seed
tags: [evaluation, explanation-theory]
updated: 2026-07-23
---


# Fidelity

How truthfully an explanation reflects the actual behavior of the model it's explaining — i.e., does the
explanation generalize correctly to other, similar instances, not just the one it was generated for.

Introduced in [[interpretability]] (Ch. 2) as the ML-formal counterpart to "truthfulness" in human
explanations. Notably, Molnar highlights that humans don't weight fidelity as heavily as they weight
selectivity, contrastiveness, and social fit — a good explanation, to a human, doesn't have to be the most
faithful one. This tension resurfaces whenever a local surrogate method (e.g. LIME) trades off fidelity
against simplicity.

## Related
- [[interpretability]]
