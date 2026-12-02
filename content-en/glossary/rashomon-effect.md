---
title: Rashomon Effect
category: glossary
chapter: 4, 15, 32
status: fleshed-out
tags: [glossary, model-multiplicity, evaluation]
updated: 2026-12-02
---


# Rashomon Effect

Source: Ch. 4, 15, 32 of the book ([raw Ch. 4](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch04), [raw Ch. 15](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch15), [raw Ch. 32](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch32))

Named after Kurosawa's 1950 film, in which four people tell incompatible versions of the same murder, each
explaining the events equally well. In ML the effect has two forms:

1. **Across models** — many models reach near-identical predictive performance while relying on different
   features or relationships (the "Rashomon set"). Performance alone does not pick out one true story.
2. **Across explanations of one model** — a single prediction can admit several equally valid explanations
   that contradict each other.

## Where the book uses it

- **[[methods-overview]] (Ch. 4)** — raised as a limit on what interpretable models tell you about the
  *data*. Interpreting a model in place of the world assumes the model's structure reflects the world; if an
  equally good model with a different structure exists, that assumption is hard to defend. The ambiguity sits
  in model selection, so no explanation method can remove it.
- **[[counterfactual-explanations]] (Ch. 15)** — the per-instance form. For one rejected applicant there are
  usually many minimal changes that flip the decision, each a valid "story". The book treats this both as a
  limitation (which of the 23 counterfactuals do you report?) and as a feature (people can pick the change that
  is actionable for them — see [[recourse]]).
- **[[evaluation]] (Ch. 32)** — appears under **consistency**: how much do explanations differ between models
  trained on the same task that make similar predictions? Molnar calls the property "tricky", because two
  models may legitimately use different features. Low consistency can then reflect a true Rashomon set, not a
  bad explanation method.

## Practical consequences

- Explaining one model explains *that model*. Before reading a feature-importance ranking as a fact about the
  world, check whether alternative models with similar error rank features differently. (Outside the book:
  Fisher, Rudin & Dominici, whose "model reliance" generalizes [[permutation-feature-importance]], extend it to
  the range of reliance over a whole set of well-performing models for exactly this reason.)
- Correlated features are a common cause: if two features carry the same information, different models (or
  different random seeds) can split the credit between them arbitrarily.
- For counterfactuals, reporting a small, diverse set (as multi-objective methods do) is a response to the
  effect, not a workaround.

## Related
- [[methods-overview]]
- [[evaluation]]
- [[counterfactual-explanations]]
- [[recourse]]
- [[permutation-feature-importance]]
- [[counterfactuals-vs-anchors]]
