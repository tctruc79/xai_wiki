---
title: Prototypes and Criticisms
category: methods
subcategory: global-agnostic
chapter: 26
status: fleshed-out
tags: [mmd-critic, example-based, prototype, criticism, kernel-methods, maximum-mean-discrepancy]
updated: 2026-07-23
---


# Prototypes and Criticisms

Source: Ch. 26 of the book ([raw](https://christophm.github.io/interpretable-ml-book/proto.html), [original](https://christophm.github.io/interpretable-ml-book/proto.html))

## Core idea

An example-based, non-parametric way to summarize a dataset (or a model's behavior over it) using **actual
instances** rather than a fitted function. A **prototype** is a real data point representative of a region of
the data; a **criticism** is a real data point poorly represented by the chosen prototypes — an outlier
relative to whatever prototypes were picked, not necessarily a global outlier. Prototypes alone (e.g. from
k-medoids, or even hand-picked) summarize the "normal" structure of the data; criticisms flag exactly what that
summary is missing. This chapter's central method, **MMD-critic** (Kim, Khanna & Koyejo 2016), is distinctive
for finding both jointly, in one unified framework, rather than needing a separate ad hoc procedure for
criticisms once prototypes are chosen.

## Mechanics: the three ingredients and the search procedure

MMD-critic needs three ingredients, plus a search strategy:

1. **A kernel function** to estimate local data density — e.g. the radial basis function kernel
   $k(\mathbf x,\mathbf x')=\exp(-\gamma\|\mathbf x-\mathbf x'\|^2)$, whose value ranges from 0 (infinitely far
   apart) to 1 (identical points), with $\gamma$ a scaling parameter controlling how quickly similarity decays
   with distance.
2. **Maximum Mean Discrepancy (MMD²)**: a measure of how different the prototype-induced distribution is from
   the true data distribution, computed as a sum of three kernel-average terms:

   $$\text{MMD}^2 = \frac{1}{m^2}\sum_{i,j=1}^m k(\mathbf z_i,\mathbf z_j) - \frac{2}{mn}\sum_{i=1}^m\sum_{j=1}^n k(\mathbf z_i,\mathbf x_j) + \frac{1}{n^2}\sum_{i,j=1}^n k(\mathbf x_i,\mathbf x_j)$$

   where $\mathbf z$ are the $m$ candidate prototypes (a subset of the data), $\mathbf x$ are all $n$ data
   points. Term 1 is average prototype-to-prototype proximity; term 2 (doubled, subtracted) is average
   prototype-to-data proximity; term 3 is average data-to-data proximity. The middle, cross term is the one
   that actually pulls MMD² toward zero: the closer the prototypes sit to the general data (not just to each
   other), the more that middle term offsets the other two. $\text{MMD}^2\to 0$ means the prototypes'
   implied density distribution matches the true data's — i.e. using *all* $n$ points as prototypes trivially
   drives MMD² to exactly zero, which is why the method needs to search for a small, informative subset rather
   than just returning "use everything."
3. **The witness function**: at any point $\mathbf x$, the difference between its average kernel-proximity to
   the full dataset and its average kernel-proximity to the current prototype set:

   $$\mathrm{witness}(\mathbf x) = \frac{1}{n}\sum_{i=1}^n k(\mathbf x,\mathbf x^{(i)}) - \frac{1}{m}\sum_{j=1}^m k(\mathbf x,\mathbf z^{(j)})$$

   Near zero means $\mathbf x$'s neighborhood is well represented by the prototypes already. A large absolute
   value flags a good criticism candidate; the **sign** carries meaning too — negative means the prototype
   distribution *overestimates* the data density there (a prototype was placed nearby but few real data points
   actually are), positive means prototypes *underestimate* it (many real data points cluster there but no
   prototype was chosen nearby).

**Algorithm**: greedily add points to the prototype set that most reduce MMD², up to a chosen count $m$; then,
independently of how prototypes were found, greedily add points that maximize a (regularized, diversity-
encouraging) objective built on the witness function, up to a chosen criticism count. The diversity-encouraging
regularizer matters because otherwise the greedy search could pile up all its criticisms in a single
under-represented cluster instead of spreading across multiple distinct gaps in the prototype coverage.

## Three ways to use it

1. **Understand the data directly** — surface representative and edge-case instances as a sanity-check or
   exploratory tool, independent of any model.
2. **Build an interpretable model**: a "nearest-prototype" classifier,
   $\hat f(\mathbf x) = \arg\max_{i\in S} k(\mathbf x,\mathbf x_i)$ over the prototype set $S$ — the prediction
   *is* the label of the nearest prototype, and the returned prototype itself doubles as the explanation. This
   has three tunable parameters (kernel type, kernel scale, number of prototypes), all optimizable inside a
   cross-validation loop; criticisms play no role in this particular use case.
3. **Audit a black-box model**: find prototypes and criticisms with MMD-critic, run them through the trained
   black box, and inspect where its predictions go wrong. The book's motivating illustration: this kind of
   check could plausibly have surfaced a notorious image-classifier bias (labeling dark-skinned people as
   gorillas) *before* deployment — not because MMD-critic guarantees catching such failures, but because a
   lack of prototypes representing certain groups, or a criticism landing on exactly the problematic case, is a
   feasible, cheap sanity check compared to manually reviewing an entire training set. A 99%-accurate model can
   still hide a serious failure in its 1%, and labels themselves can be wrong — reviewing a curated set of, say,
   a few thousand prototypes and criticisms is tractable in a way that exhaustively auditing the full dataset
   is not.

## Worked example: handwritten digits

Running MMD-critic on a handwritten-digit dataset produces prototypes that visibly capture different writing
styles for the same digit. Because the prototype search is run globally across the whole dataset rather than
with a fixed quota per digit class, the number of prototypes ends up uneven across digits — some digits get
more prototypes than others, reflecting how much stylistic variation MMD-critic's density-matching found
necessary to capture that digit's distribution well.

## Strengths (complete list)

- **Empirically validated**: in a user study, participants matching unlabeled images to one of two classes
  performed *better* when shown prototypes + criticisms than when shown random examples from each class — a
  rare case in this book of a method with direct human-subject evidence behind it.
- **Number of prototypes/criticisms is a free, tunable choice** — you decide the resolution of the summary.
- **Works on any data type / any model**, since it only needs a kernel defined over the input space, never
  model internals.
- **Simple to implement**; flexible enough to serve all three use cases above (data understanding, interpretable
  model, black-box audit) from the same machinery.
- **Criticism-finding is decoupled from how prototypes were chosen** — works even with hand-picked prototypes
  or ones derived from k-medoids or any other clustering procedure, not just MMD-critic's own greedy search.

## Weaknesses (complete list)

- **The prototype/criticism distinction is a function of an arbitrary cutoff** (how many prototypes you chose).
  Pick too few prototypes and today's "criticisms" simply reflect *under-coverage*; add more prototypes and the
  same points might become well-represented and stop being criticisms — the boundary between the two categories
  isn't a fixed property of the data, it moves with your budget.
- **No principled way to pick the number of prototypes/criticisms** outside the classifier use case, where a
  scree plot of MMD² vs. prototype count (choosing where the curve flattens) can guide the choice. For
  unsupervised, exploratory use, it's mostly a UX / human-attention-budget call (e.g. how many images can a
  person realistically review).
- **Kernel choice and its scaling parameter are similarly under-determined** outside the classifier use case,
  where cross-validation can at least tune them; for purely unsupervised use, this is genuinely unresolved
  (though the book notes this is a shared problem across unsupervised methods generally, not unique to
  MMD-critic).
- **Uses all features/dimensions as given** — irrelevant features (e.g. raw pixels instead of a learned
  embedding) distort distance and density estimates unless you pre-project onto a more relevant representation
  first.
- **Software is comparatively immature** — some reference code exists but isn't fully packaged, though a later
  Protodash variant (with claimed advantages over MMD-critic) and a pip-installable reimplementation exist.

## Related

- [[surrogate-models]] — the other "explain the whole model/dataset with something simpler" global strategy;
  surrogate models distill a *function*, prototypes/criticisms curate *examples* — worth contrasting when
  deciding which global explanation style fits an audience.
- [[interpretability]] — nearest-prototype models are a clean instance of the "simulatable" flavor of
  interpretability (a human can literally point at the returned prototype as the explanation).
- [[influential-instances]] — both are example-based, but influential instances are chosen for their effect on
  *training* (which points, if removed, change the model), while prototypes/criticisms are chosen to represent
  the *data distribution* itself, independent of any specific model's training process.
- [[black-box]] — MMD-critic's model-auditing use case is a lightweight, example-based alternative to opening
  up the black box directly.
