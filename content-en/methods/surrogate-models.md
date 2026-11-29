---
title: Surrogate Models
category: methods
subcategory: global-agnostic
chapter: 25
status: fleshed-out
tags: [global-surrogate, approximation, model-distillation, r-squared]
updated: 2026-07-23
---


# Surrogate Models

Source: Ch. 25 of the book ([raw](https://christophm.github.io/interpretable-ml-book/global.html), [original](https://christophm.github.io/interpretable-ml-book/global.html))

## Core idea

Train an inherently interpretable model (linear regression, decision tree, ...) to predict the **[[black-box]]
model's predictions**, not the real labels. Interpret the surrogate instead of the black box. "Solving machine
learning interpretability with more machine learning," as Molnar puts it — the strategy is borrowed directly
from engineering, where a cheap, fast **approximation model / emulator / response-surface model / metamodel**
stands in for an expensive-to-evaluate simulation. The one difference here: instead of approximating a physical
process, the surrogate approximates a machine learning model's prediction function.

This is a purely **post-hoc, model-agnostic** approach in the strongest sense: it needs only a dataset and the
black box's prediction function, never its internals, so the choice of black-box model type and surrogate model
type are fully **decoupled** — swap the underlying black box for a completely different model class and the
surrogate method itself doesn't change at all.

## Mechanics, step by step

1. **Choose a dataset $\mathbf X$.** Could be the black box's own training data, fresh data from the same
   distribution, a subset, or even a synthetic grid of points — this choice directly controls which region of
   input space the surrogate ends up being faithful to.
2. **Get the black box's predictions** on $\mathbf X$ — these predictions, *not* the real labels, become the
   surrogate's training target.
3. **Pick an interpretable model class** for $g$: e.g. a linear model $g(\mathbf x)=\beta_0+\beta_1x_1+\ldots+
   \beta_px_p$, or a decision tree $g(\mathbf x)=\sum_m c_m\, \mathbb 1\{\mathbf x\in R_m\}$.
4. **Fit $g$** on $\mathbf X$ to predict the black box's predictions (never the true $y$).
5. **Measure fidelity** — how well $g$'s outputs match the black box's outputs, typically via $R^2$ (formula
   below).
6. **Interpret $g$** using whatever interpretation tools apply to that model class (coefficients for a linear
   model, the tree structure for a decision tree, etc.).

Because the true outcome never enters the surrogate's training target, a surrogate model's interpretation is a
claim about **the black box**, not about the real-world phenomenon — even a poorly-performing black box gets a
"faithful" surrogate if $R^2$ is high on the black box's own predictions, and that faithfulness is then
completely irrelevant to how well anything actually reflects reality. Conversely, the surrogate's validity
doesn't depend on the black box being *good* — only on how closely it tracks whatever the black box does,
good or bad; but of course if the black box itself is bad, an accurate surrogate of it is a faithful
description of something irrelevant.

Restricting or reweighting the dataset — e.g., weighting instances by proximity to one specific instance of
interest — turns this exact same recipe into a **local** surrogate model, no longer describing the whole input
space but just the neighborhood around one prediction. This localized version is precisely the idea underlying
[[lime]].

## The fidelity metric, spelled out

$$R^2 = 1 - \frac{SSE}{SST} = 1 - \frac{\sum_{i=1}^n (\hat y_*^{(i)} - \hat y^{(i)})^2}{\sum_{i=1}^n (\hat y^{(i)} - \bar{\hat y})^2}$$

where $\hat y_*^{(i)}$ is the surrogate's prediction for instance $i$, $\hat y^{(i)}$ is the **black box's**
prediction (the surrogate's actual target, not the ground truth), and $\bar{\hat y}$ is the mean of the black
box's predictions. SSE is the sum of squared errors between surrogate and black box; SST is the total variance
in the black box's own predictions. $R^2$ close to 1 (low SSE) means the surrogate tracks the black box's
output variance almost perfectly — a genuinely faithful stand-in. $R^2$ close to 0 (high SSE) means the
surrogate fails to capture the black box's behavior at all.

## The explicit fidelity trade-off

This is the clearest instance in the whole book of trading [[fidelity]] for simplicity: high $R^2$ means the
interpretable model is a trustworthy stand-in for the black box, but the book is explicit that **there's no
principled cutoff** for "close enough" — is 80% variance explained fine? 50%? Do you need 99%? And a single
global $R^2$ number can be actively misleading: the surrogate could be excellent on one subset of the data and
badly divergent on another, with the aggregate $R^2$ masking exactly where it breaks down — so a single fidelity
number is itself an incomplete summary of fidelity, not just an imperfect one.

## Worked examples from the book

- **Bike rentals**: a CART decision tree trained as a surrogate for a support vector machine (SVM) achieves
  $R^2=0.76$ on test data — a reasonably good, but not perfect, approximation. The surrogate tree's terminal
  nodes show it predicts more rentals when temperature is above 13°C and when the count from two days prior was
  higher — genuinely useful, human-readable structure extracted from an otherwise opaque SVM. Since $R^2$
  isn't 1, the book is explicit that you could *not* simply throw away the SVM and use the tree instead without
  losing something.
- **Penguin sex classification**: a decision tree surrogate for a random forest classifier reaches $R^2=0.71$
  — again a decent but imperfect fit, illustrating the same "somewhat but not perfectly faithful" middle ground
  that's typical in practice, not just a hypothetical edge case.

## Strengths (complete list)

- **Flexible**: any interpretable model class works as $g$, and the black box can be swapped freely without
  changing the method — the choice of black box and surrogate are fully decoupled. Practically, this means you
  can produce *multiple* explanations of the same black box for different audiences from the exact same
  starting point (e.g. a linear surrogate for a team familiar with regression coefficients, a tree surrogate
  for a team that reads decision trees more naturally) — and if you later swap in a better-performing black
  box, you don't have to change your interpretation method at all.
- **Very intuitive**: easy to implement, and — per the book — easy to explain even to people without a data
  science or ML background.
- **$R^2$ gives a simple, checkable fidelity metric** for how good the approximation is.

## Weaknesses (complete list)

- **Conclusions are strictly about the model, never validated against the true outcome** — the surrogate never
  sees real labels, so its interpretation says nothing directly about the real-world phenomenon the black box
  was trained to predict.
- **No agreed-upon fidelity threshold** for $R^2$ — 80%? 50%? 99%? The book leaves this genuinely unresolved.
- **A globally acceptable $R^2$ can mask locally poor approximation** in specific data regions — the surrogate
  might nail one subset of the data and diverge badly on another, invisibly, behind one aggregate number.
- **Inherits every limitation of whatever interpretable model class you pick** for $g$ (a linear surrogate
  inherits linear regression's limitations, a tree surrogate inherits decision trees' limitations, etc.).
- **Contested premise**: some practitioners argue no model is "intrinsically interpretable" in the first place
  — not even linear models or decision trees — and that surrogate modeling can create a dangerous *illusion* of
  interpretability rather than real insight. If you hold this view, the book concedes the whole approach isn't
  for you.

## Related

- [[lime]] — the local counterpart to this global surrogate strategy: the same "fit an interpretable model to a
  black box's predictions" idea, applied to perturbations around a single instance instead of the whole input
  space
- [[prototypes-and-criticisms]] — a different "explain the whole model simply" strategy: instead of fitting a
  simpler model, it selects representative and poorly-represented *instances* to characterize model/data
  behavior. Both are global, model-agnostic simplification strategies, but one distills a function and the
  other curates examples.
- [[fidelity]] — surrogate models make the fidelity/simplicity trade-off completely explicit via the $R^2$
  metric; this page is the clearest worked example of that tension in the book
- [[interpretability]] — surrogate modeling is essentially interpretability-by-substitution
- [[black-box]] — the object being approximated; surrogate models are one of the main strategies the book
  offers for making a black box tractable without opening it up
