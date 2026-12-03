---
title: About the Book
category: synthesis
chapter: 0
status: fleshed-out
tags: [overview, scope, audience, third-edition]
updated: 2026-12-03
---


# About the Book

Source: the book's front page ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch00), [original](https://christophm.github.io/interpretable-ml-book/index.html))

A short synthesis page for a question the chapter pages don't answer on their own: what *is* this book, who
is it for, and what changed in the edition this wiki is built from. Useful as the one page to point to before
sending someone into [[methods-overview]] or [[method-map]] cold.

## What the book is

*Interpretable Machine Learning: A Guide for Making Black Box Models Explainable*, by Christoph Molnar, is a
single-author, continuously-updated reference (now in its 3rd edition) on making ML models and their
predictions interpretable. Its own one-line framing of the problem: "computers usually don't explain their
predictions," and that causes real problems — "ranging from trust issues to undetected bugs." That phrase is
the book's version of the same point [[interpretability]] (Ch. 2) makes at length: accuracy alone is an
incomplete description of most real-world tasks.

## Scope and structure

The book's own description of its shape maps directly onto how this wiki is organized (see `CLAUDE.md` §1-2):

1. **Concepts first.** Before any method, the book establishes what interpretability even means, why it
   matters, and how to evaluate a method's output — [[interpretability]], [[goals-of-interpretability]],
   [[methods-overview]], [[data-and-models]].
2. **Interpretable models.** Simple models that are readable by construction — linear/logistic regression,
   decision trees, decision rules — covered before anything model-agnostic, because they're the baseline every
   later trade-off gets measured against.
3. **Model-agnostic methods**, the book's actual center of gravity, split into:
   - **Local** methods that explain one prediction: [[lime]], [[shapley-values]]/[[shap]],
     [[counterfactual-explanations]], [[anchors]], [[ceteris-paribus]].
   - **Global** methods that describe the model as a whole: [[partial-dependence-plot]],
     [[accumulated-local-effects]], [[permutation-feature-importance]], [[lofo-importance]],
     [[surrogate-models]].
4. **Neural-network-specific methods** — [[saliency-maps]], [[learned-features]], [[detecting-concepts]],
   [[adversarial-examples]], [[influential-instances]] — for cases where differentiability or internal
   structure can be exploited, which model-agnostic methods deliberately ignore.

The book's own summary is explicit that model-agnostic methods are the heart of the project: some (LIME,
Shapley values) explain individual predictions, others (permutation importance, ALE) describe general
feature-prediction relationships, and "all interpretation methods are explained in depth and discussed
critically" — strengths, weaknesses, and how to read the output, not just the mechanics. That critical,
weigh-the-trade-offs stance is exactly what [[method-map]]'s "shared failure modes" table tries to carry
forward for this wiki.

## Audience

The book targets ML practitioners, data scientists, statisticians, students, teachers, and researchers. It
expects a basic working knowledge of machine learning and university-level math to follow the theory sections
in full, but is explicitly designed so the intuitive explanation at the start of each chapter stands on its
own without that math — a two-tier structure ("read the intuition" vs. "read the formalism") that this wiki's
synthesis pages tend to mirror: the prose explains the idea, the book (and `raw/`) carries the full notation.

## Why Molnar wrote it

The book began as a side project during Molnar's time as a statistician in clinical research — he expected to
find a comprehensive guide to interpreting ML models and found only scattered papers and blog posts, so he
wrote the resource he wished had existed. It has since become a widely cited reference (cited thousands of
times, used in courses, relied on by practitioners) and, by his own account, reshaped his career: it led him
into a PhD specifically on interpretable machine learning, and later into working independently as a writer,
educator, and consultant. That trajectory — a personal knowledge gap closed by writing the missing resource —
is the same shape as this wiki's own stated purpose (`CLAUDE.md` intro): a living synthesis built around one
source, maintained because reading alone doesn't make the knowledge navigable later.

## What's new in the 3rd edition

Molnar characterizes the 3rd edition as "both a small and a big update":

- **Small, in page count.** Only two genuinely new method chapters were added — [[lofo-importance]] (Ch. 24)
  and [[ceteris-paribus]] (Ch. 12) — plus two new introductory chapters, [[methods-overview]] (Ch. 4) and
  [[goals-of-interpretability]] (Ch. 3).
- **Big, in structure and craft.** The introduction was reorganized to be leaner but more insightful (this is
  the Ch. 1-5 arc this wiki files under `wiki/concepts/`). The running data examples got more depth —
  Molnar added correlation checks and more nuanced analysis, and replaced the old cancer dataset with the
  more approachable Palmer penguins dataset, which is why [[data-and-models]] and several method pages use
  penguins as the worked example rather than a medical dataset. Tip/warning boxes were added throughout to
  flag common misuse of a method. The whole book was re-rendered with Quarto instead of bookdown — invisible
  to a casual reader, but it's what made the book's own repository easier to maintain long-term, which in
  turn is why this wiki can keep fetching clean raw chapters from a stable site structure (see `CLAUDE.md`
  §2's slug table).

## License and attribution

CC BY-NC-SA 4.0 — free to read, share, and adapt non-commercially with attribution, which is the license this
whole wiki project (`CLAUDE.md` §3) relies on to justify archiving full chapter text under `raw/book/`.

## Related
- [[introduction]] — Ch. 1, the book's own map of its argument, one level more detailed than this page
- [[methods-overview]] — Ch. 4, one of the two chapters new to the 3rd edition, and the taxonomy [[method-map]] fills in
- [[goals-of-interpretability]] — Ch. 3, the other chapter new to the 3rd edition
- [[lofo-importance]] — Ch. 24, the 3rd edition's new method chapter on retrain-based importance
- [[ceteris-paribus]] — Ch. 12, the 3rd edition's new method chapter on single-instance sensitivity curves
- [[data-and-models]] — Ch. 5, carries the penguins dataset introduced in this edition
- [[method-map]] — the wiki's own synthesis of every method this book covers, built on the scope described here
