---
title: Black Box Model
category: glossary
chapter: A
status: fleshed-out
tags: [glossary, model-agnostic, terminology]
updated: 2026-12-02
---


# Black Box Model

Source: Appendix A of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ)), used throughout Ch. 1–34

A model whose internal mechanism can't be understood just by inspecting its parameters — typical of neural
networks and large ensembles, where the sheer number and interaction of parameters exceeds what a human can
mentally simulate. The opposite is a **white box**, which the book simply calls an *interpretable model*: a
model whose parameters can be read directly (see [[interpretability]]).

## Why the term carries so much weight

Appendix A adds one sentence that defines a whole branch of the book: **model-agnostic methods treat machine
learning models as black boxes, even if they are not.** "Black box" is therefore less a property of the model
than a *stance* taken by the explanation method — the method only feeds inputs in and reads predictions out.
This is why [[lime]], [[shap]], [[partial-dependence-plot]] and [[permutation-feature-importance]] work on any
model, and also why they can't exploit structure a model does expose, the way reading a [[linear-regression]]
coefficient directly can.

The stance has three consequences that recur across chapters:

- **Portability** — one method, any model, any library. The same explanation format can be reused when the
  underlying model is swapped ([[methods-overview]], Ch. 4).
- **Probing off the data** — to learn anything, the method must query the black box on new, often synthetic
  inputs (perturbations, permutations, grid values). When features are correlated, those inputs can be
  unrealistic, which is the shared failure mode of PDP, PFI, Shapley values and LIME.
- **Approximation** — some methods replace the black box with something readable: [[surrogate-models]] fits a
  global white-box stand-in, LIME a local one. Their value then depends on [[fidelity]].

## The counter-position

[[methods-overview]] (Ch. 4) cites Rudin's argument that for high-stakes decisions one should use an
interpretable model instead of explaining a black box after the fact. The book takes this seriously — the
interpretable-model chapters (Ch. 6–11) come first — but also argues that when a black box predicts better,
post-hoc methods let you keep that performance. Ch. 34 ([[future-of-interpretability]]) frames the shift from
assumption-heavy transparent models to assumption-free black boxes plus model-agnostic tools as the likely
direction of the field.

## Related
- [[interpretability]]
- [[ml-terms]]
- [[surrogate-models]]
- [[methods-overview]]
- [[fidelity]]
- [[future-of-interpretability]]
- [[adversarial-examples]] — black-box attacks need only query access, the same access model-agnostic methods use
