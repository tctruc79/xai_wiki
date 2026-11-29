---
title: Black Box Model
category: glossary
chapter: A
status: seed
tags: [glossary, model-agnostic, terminology]
updated: 2026-07-23
---


# Black Box Model

A model whose internal mechanism can't be understood just by inspecting its parameters — typical of neural
networks and large ensembles, where the sheer number and interaction of parameters exceeds what a human can
mentally simulate. The opposite is a **white box** / "interpretable model," where the internals are directly
readable (see [[interpretability]]).

Promoted out of [[ml-terms]] (Appendix A) into its own page because it's the load-bearing assumption behind
an entire branch of the book: **model-agnostic explanation methods are explicitly designed to treat *any*
model as a black box**, whether or not it technically is one. This is why methods like [[lime]], [[shap]],
[[partial-dependence-plot]], and [[permutation-feature-importance]] only ever query a model's inputs/outputs
and never its internals — that's what makes them portable across model types, and it's also their core
limitation (they can't exploit structure a model *does* expose, the way reading a [[linear-regression]]
coefficient directly can).

[[surrogate-models]] takes the black-box framing furthest: it approximates the black box's input-output
behavior with a simpler, white-box stand-in — trading [[fidelity]] for interpretability rather than opening
the box at all.

## Related
- [[interpretability]]
- [[ml-terms]]
- [[surrogate-models]]
- [[methods-overview]]
