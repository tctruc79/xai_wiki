---
title: Ceteris Paribus Plots
category: methods
subcategory: local-agnostic
chapter: 12
status: fleshed-out
tags: [local-explanation, sensitivity-analysis, feature-effect, visualization]
updated: 2026-12-02
---


# Ceteris Paribus Plots

Source: Ch. 12 of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch12), [original](https://christophm.github.io/interpretable-ml-book/ceteris-paribus.html))

## Core idea

"Ceteris paribus" (CP) — Latin for "other things equal" — plots show how a *single instance's* prediction
changes as *one feature* is swept across its range while every other feature value is held fixed at that
instance's observed values (Kuźba, Baranowska & Biecek 2019). It's the simplest possible model-agnostic
method, and Molnar deliberately opens the book's local-explanation chapters with it: the Latin name sounds
intimidating, but the idea — vary one input, watch the output, plot it — needs almost no machinery to
understand. Don't mistake that simplicity for a lack of power, though: creatively combining several CP curves
gets you further than the name suggests, and CP is the foundational building block for two more famous
methods. [[individual-conditional-expectation]] (ICE) is the collection of *all* instances' CP curves overlaid
in one plot; the global partial dependence plot ([[partial-dependence-plot]]) is the pointwise average of all
CP curves in a dataset. All three share one figure in the book: CP curves are literally the raw material ICE
and PDP are built from.

## Mechanics

**Numeric feature $j$, instance $\mathbf{x}^{(i)}$:**

1. Build an equidistant grid $z_1,\ldots,z_K$ spanning the feature's range (typically $z_1=\min(\mathbf{x}_j)$,
   $z_K=\max(\mathbf{x}_j)$).
2. For each grid value $z_k$: create the variant $\mathbf{x}^{(i)}_{x_j:=z_k}$ (instance $i$ with feature $j$
   overwritten) and record the prediction $\hat{f}(\mathbf{x}^{(i)}_{x_j:=z_k})$.
3. Plot the line through $\{(z_k, \hat{f}(\mathbf{x}^{(i)}_{x_j:=z_k}))\}_{k=1}^K$, with a dot marking the
   instance's actual observed value and prediction.

**Categorical features** get the same idea without a "line": create one variant per unique category, predict,
and draw a bar or dot plot with categories on the x-axis. The finer the grid, the smoother the curve — at the
cost of one model call per grid point per instance/feature pair; still cheap and trivially parallelizable, and
the whole procedure needs no gradient access, no retraining, nothing but the ability to call `predict()`.

**Worked examples from the book:**

- A random forest predicting P(female) for penguins: for the first test-set Adelie penguin (bill depth 20.6mm,
  actually male), decreasing bill depth *first slightly increases* predicted P(female), then *sharply
  decreases* it — a non-monotonic curve a single coefficient could never show.
- An SVM predicting bike rentals on a winter day with good weather: sweeping each feature one at a time shows
  that the rental count two days prior would shift the prediction the most, higher temperature would have
  helped, and switching to a non-workday would have hurt — read off a small multiple of CP curves, one per
  feature, sharing a y-axis.
- Overlaying CP curves for **different models** (linear model, decision tree, random forest, SVM) on the same
  temperature→bike-rentals relationship makes the models' different inductive biases visually obvious: the
  linear model draws a straight line, the tree jumps once, the random forest and SVM both smooth into a curve
  that flattens (and, for the SVM, slightly declines) at high temperatures.
- CP curves can be packaged as minimalist Tufte-style sparklines for a compact side-by-side view across many
  features at once.

The technique generalizes well beyond "one line": overlay curves across models or hyperparameter settings to
compare them, across output classes for multi-class problems, across individual data points (this *is* ICE),
or after subsetting the data (e.g., by a binary feature) before comparing curves.

## Strengths

- **Dead simple to compute and understand** — a great entry point for beginners and for explaining
  model-agnostic interpretation to non-experts, before reaching for [[shap]]/[[shapley-values]] or [[lime]].
- **Fixes a blind spot of attribution methods**: SHAP/LIME tell you *how much* a feature contributed to one
  prediction, but not how *sensitive* the prediction is to nearby changes in that feature's value — CP fills
  exactly that gap, and Molnar explicitly recommends pairing them.
- **Flexible building block**: creatively overlaying/coloring/subsetting CP curves across models, classes,
  hyperparameters, and data points gets you a long way before needing anything fancier.

## Limitations

- **One feature at a time** — no direct way to see two-feature interactions (you can manually vary a
  continuous feature against a binary one on the same plot, but it's a manual, ad hoc process, not something
  the method does for you).
- **Correlation breaks realism**: sweeping one feature while freezing the others can walk the instance off the
  data manifold into combinations that never occur. The book's own illustration: manipulating a penguin's bill
  depth produces a point that's realistic *if you only look at bill depth vs. body mass*, and realistic *if you
  only look at bill depth vs. species* — but unrealistic once body mass, species, and the new bill depth are
  all considered jointly. Pairwise-plausible is not enough; this is the same underlying issue that afflicts
  [[partial-dependence-plot]] and motivates [[accumulated-local-effects]] at the global level. One partial
  mitigation is restricting the plotted range for correlated features, though that then requires *some* model
  or rule for picking the restricted range.
- **Easy to over-read causally**: a CP curve reflects the model's learned function, not necessarily a
  real-world causal relationship (a causal reading needs a causal model, full stop) — and the "lower barrier to
  showing a simple line plot to non-experts" makes this temptation worse than for more technical methods.

## Software

Implemented in the R `ceterisParibus` package (with a Python port), or via any ICE-capable tool (ICEBox, `iml`)
by feeding it a "dataset" containing only the one instance of interest — though a dedicated CP package makes
comparing multiple curves easier.

## Related

- [[individual-conditional-expectation]] — ICE is literally "all the CP curves of a dataset, one plot"; read
  together
- [[partial-dependence-plot]] — the global average of CP/ICE curves
- [[accumulated-local-effects]] — the global-level fix for the same correlation problem CP suffers from locally
- [[shapley-values]] / [[shap]] / [[lime]] — attribution methods CP complements (sensitivity vs. contribution)
- [[interpretability]] — CP plots are the book's opening illustration of model-agnostic interpretation
- [[pdp-ice-ale]] — comparison page for the feature-effect family CP curves start
