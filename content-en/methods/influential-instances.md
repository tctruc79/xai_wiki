---
title: Influential Instances
category: methods
subcategory: neural-network
chapter: 31
status: fleshed-out
tags: [influence-functions, training-data, robust-statistics, model-debugging, dfbeta, cooks-distance]
updated: 2026-07-23
---


# Influential Instances

Source: Ch. 31 of the book ([raw](https://christophm.github.io/interpretable-ml-book/influential.html), [original](https://christophm.github.io/interpretable-ml-book/influential.html))

## Core idea

Every other method in this cluster — and most of the book — explains a prediction by perturbing or attributing
to **features** of the instance being predicted, treating the trained model as fixed. Influential instances flip
the axis entirely: a learner is a function that takes training data $(\mathbf{X}, \mathbf{y})$ and produces a
model, so this chapter asks which **training data points**, if deleted, would most change the model's fitted
parameters or its predictions. This is the book's most direct training-data-centric explanation — where
[[shapley-values]]/[[shap]]/[[lime]]/[[partial-dependence-plot]]/[[permutation-feature-importance]] hold the
model fixed and vary the input features, influential-instance methods hold the input fixed and treat the model
as a function *of the training set*.

The whole family is grounded in classical **robust statistics** — the study of how sensitive an estimate (a
mean, a regression coefficient) is to individual data points or to violations of modeling assumptions. The
book's own illustration: estimate average income by asking ten random people on the street. How much can one
person's answer move your estimate? Two ways to find out: literally recompute the mean ten times, each time
leaving one person's answer out (**deletion**), or mathematically derive how an infinitesimal upweighting of one
answer would move the estimate (**influence function**, a first derivative). The concrete answer for the mean is
"a lot" — the mean scales linearly with the largest single value — whereas the median barely moves even if the
richest respondent's income were multiplied tenfold, because the median only depends on rank, not magnitude.
Both principles — retrain-and-compare, or differentiate-and-approximate — carry over directly to fitted model
parameters and predictions.

**Outlier vs. influential instance — a distinction the chapter is careful to draw.** An outlier is simply far
from the rest of the data by some distance metric (a 5 kg newborn; a loan account with a large negative balance
among mostly-checking accounts) — a property of the *feature values alone*. An influential instance is one whose
removal substantially changes the *fitted model* — a property that depends on the *target value* too, not just
the features: a high-leverage point with a "boring," unsurprising target may not move the model much at all when
removed. Outliers are often, but not always, influential; the two concepts overlap without being identical. This
pairs naturally with [[prototypes-and-criticisms]]'s "criticisms" — both direct scrutiny toward specific data
points — though criticisms flag points a *data summary* fails to represent, while influential instances flag
points that most change a *trained model*, a related but distinct question.

**Why this helps understand a model.** Influential-instance analysis answers questions ordinary feature-based
methods cannot: which training instances were most influential overall, for the model's parameters or
predictions; which training instances were most influential for one *particular* prediction; and, implicitly,
how robust is this model — should we trust a fit where a single instance swings the parameters substantially?
That last question is itself a red flag worth investigating further, independent of any specific downstream use.

## Two families of methods

### Deletion diagnostics

The classical robust-statistics answer: retrain the model with instance $i$ removed and directly measure the
change. Two named measures dominate the literature, both requiring full retraining per instance examined.

- **DFBETA** measures the change in *model parameters*: $DFBETA_i = \boldsymbol\beta - \boldsymbol\beta^{(-i)}$,
  the weight vector fit on all data minus the weight vector fit with instance $i$ excluded. Intuitive, but only
  defined for models that *have* weight parameters — logistic regression, neural networks — not decision trees,
  tree ensembles, or many SVM formulations.
- **Cook's distance** (Cook 1977) measures the change in *predictions* instead, so it needs no model parameters
  at all: $D_i = \frac{\sum_{j=1}^n(\hat y_j - \hat y_j^{(-i)})^2}{p\cdot MSE}$ — the sum of squared prediction
  differences across the whole dataset when instance $i$ is dropped, scaled by the number of features $p$ times
  the mean squared error (the same denominator for every instance, so it doesn't affect relative ranking).
  Designed around linear regression's MSE, which limits its direct applicability to other loss types
  (classification, in particular, has no natural analog for the denominator).
- A **generalized deletion-influence measure**, not tied to any particular model class, simply takes the mean
  absolute prediction difference instead of Cook's squared-and-scaled version:
  $\text{Influence}^{(-i)} = \frac{1}{n}\sum_{k=1}^n |\hat y_k - \hat y_k^{(-i)}|$, or, narrowed to explain a
  single prediction $k$: $\text{Influence}_k^{(-i)} = |\hat y_k - \hat y_k^{(-i)}|$. The same pattern generalizes
  further still — replace "prediction" with "loss," "feature importance," or even "which feature the decision
  tree chose for its first split," and you get a deletion-influence measure for that quantity instead.

**Worked example (penguins).** Training a random forest to predict penguin sex from body measurements, and
measuring influence as the change in predicted probability of "female" when each of 222 training instances is
individually removed and the model retrained: the single most influential instance changes the average predicted
probability by about 1.2 percentage points — a real, non-trivial shift from removing just one row. To make the
result usable beyond "here's a table of the top 10 instances and their raw feature values" (not very informative
on its own), the book fits a shallow decision tree that predicts *influence* as a function of the instance's own
features — a diagnostic, structure-finding use of an interpretable model, not a real predictive one — revealing
that penguins with deep bills were the most influential instances overall for that model. Repeating this for the
influence of every training instance on one *specific* test prediction (instance 8) shows penguins with high body
mass and deep bills were the most influential for that particular prediction — a counterfactual-flavored
question ("how would this one prediction have changed had we never seen this training row?") answered
instance-by-instance.

**The scaling problem.** This whole family requires retraining once per training instance examined — for $n$
training points, $n$ full retrainings. The book's back-of-envelope: a model that takes one day to train, with
1,000 training instances, needs roughly 3 years of unparallelized compute to compute deletion diagnostics for
every instance. Prohibitive at any realistic scale without heavy parallelization.

### Influence functions

Koh & Liang (2017) sidestep retraining altogether by **upweighting** an instance infinitesimally in the loss
instead of deleting it, then using calculus (gradient and Hessian) to approximate how the model's parameters
would shift — no retraining required, at the cost of an approximation.

**The setup.** Rather than solving the empirical risk minimization problem after removing instance $z$, upweight
it by an infinitesimal $\epsilon$:
$$\hat{\boldsymbol\theta}_{\epsilon,\mathbf{z}} = \arg\min_{\boldsymbol\theta\in\Theta}\left(\frac{1}{n}\sum_{i=1}^n L(\mathbf{z}^{(i)},\boldsymbol\theta) + \epsilon L(\mathbf{z},\boldsymbol\theta)\right)$$
Differentiating with respect to $\epsilon$ at $\epsilon=0$ gives the influence of upweighting $\mathbf{z}$ on the
parameters:
$$I_{\text{up,params}}(\mathbf{z}) = \left.\frac{d\hat{\boldsymbol\theta}_{\epsilon,\mathbf{z}}}{d\epsilon}\right|_{\epsilon=0} = -H_{\hat{\boldsymbol\theta}}^{-1}\nabla_{\boldsymbol\theta}L(\mathbf{z},\hat{\boldsymbol\theta})$$
— minus the inverse Hessian (the loss surface's local curvature, $H_{\boldsymbol\theta} =
\frac{1}{n}\sum_i \nabla^2_{\hat{\boldsymbol\theta}} L(\mathbf{z}^{(i)},\hat{\boldsymbol\theta})$, itself
expensive to compute exactly for high-dimensional models, though Koh & Liang give efficient approximation
tricks) times the gradient of $\mathbf{z}$'s own loss with respect to the parameters. Geometrically this is
exactly one Newton step on a quadratic (second-order Taylor) expansion of the loss around the current fitted
parameters — an *approximation* of what full retraining-without-$z$ would actually produce, not the exact answer.
Deleting an instance corresponds to upweighting by $-\frac{1}{n}$, so
$\hat{\boldsymbol\theta}_{-\mathbf{z}} \approx \hat{\boldsymbol\theta} - \frac{1}{n}I_{\text{up,params}}(\mathbf{z})$.

**Chaining to a test prediction.** Applying the chain rule extends this from "influence on parameters" to
"influence on one specific test-instance prediction or loss":
$$I_{\text{up,loss}}(\mathbf{z},\mathbf{z}_{test}) = -\nabla_{\boldsymbol\theta}L(\mathbf{z}_{test},\hat{\boldsymbol\theta})^T H_{\boldsymbol\theta}^{-1}\nabla_{\boldsymbol\theta}L(\mathbf{z},\hat{\boldsymbol\theta})$$
— informally, "how strongly the test instance reacts to a change in parameters" times "how much upweighting the
training instance $\mathbf{z}$ moves those parameters," which can also be read as a learned-similarity measure
between the training and test instance, as captured by the model's own gradients.

**The catch.** This machinery needs a loss that is **twice differentiable** with respect to the model's
parameters — fine for logistic regression, neural networks, and SVMs (with a smoothed substitute for
non-differentiable losses like hinge loss, applied only for the influence calculation while the model itself is
still trained with its native loss) — but simply unavailable for tree-based models (random forests, boosted
trees, plain decision trees), which have no usable parameter gradient at all.

## Applications

- **Model debugging.** Sort training instances by influence and audit the highest-influence ones first — Koh &
  Liang show empirically that this beats both random inspection and inspecting only misclassified/high-loss
  points, since an instance can be influential without being obviously wrong-looking.
- **Domain-mismatch diagnosis.** For a wrong prediction on out-of-distribution data (e.g. a surgical-outcome
  model trained at one hospital performing poorly at another), the most influential training instances for the
  failing predictions often reveal *which subgroup* the training data under-represented — e.g. discovering the
  second hospital's patients skew older, and that the (few) older patients in the original training set are the
  most influential instances for the mispredictions, pointing directly at what additional data is needed.
- **Fixing/prioritizing training data under a review budget.** When only a limited number of training rows can
  be manually checked for correctness (e.g. messy, handwritten hospital records that take an hour each to
  verify), selecting the most *influential* rows for review is empirically better than selecting rows with the
  highest loss or the most obviously wrong-looking values (Koh & Liang).
- **Poisoning / adversarial training data.** The same influence-function gradients used to *find* influential
  instances can be run in reverse to *construct* them: crafting new training points that, once included in
  training, corrupt future predictions on chosen test instances — a training-time counterpart to
  [[adversarial-examples]]'s test-time perturbations.
- **Group influence** extensions (Koh et al. 2019) identify jointly-influential *subsets* of training data,
  rather than scoring instances one at a time — relevant since a group of individually-modest-influence
  instances can still be jointly influential.
- The underlying template generalizes far beyond predictions: "what happens to [loss / feature importance /
  which feature a tree splits on first] when we delete or upweight instance $z$?" is answerable for any of these
  quantities, not just $\hat y$.

## Strengths

- The only method family in this book that points directly at **which specific training rows** to check for
  errors — most other methods explain predictions or global behavior without ever naming a training instance to
  go inspect.
- Deletion diagnostics are **fully model-agnostic** — they need nothing but the ability to retrain and compare
  predictions/parameters.
- Influence functions **generalize** to any "what happens to X if we delete/upweight $z$" question (loss,
  feature importance, split choice — not only predictions).
- Enables **comparing different models beyond predictive performance** — two models with identical accuracy can
  have very different influence structures, revealing they rely on the data in different ways and may fail in
  different scenarios.
- Directly usable to **construct adversarial/poisoning training data**, extending the method's reach from
  diagnosis to (proactive, stress-testing) attack construction.

## Limitations

- Deletion diagnostics are **expensive to calculate** — full retraining per instance, though the book notes
  computing power has historically made previously-unthinkable calculations routine within a decade, so this
  may matter less over time.
- Influence functions require a model with a **twice-differentiable loss with respect to its parameters** —
  ruling out tree-based methods (random forests, boosted trees, decision trees) entirely, even though these are
  common in practice.
- Influence functions are **only an approximation** — the quadratic expansion around current parameters can
  diverge from what actually happens upon retraining; Koh & Liang found close agreement in their own
  experiments, but there is no general guarantee the approximation stays accurate.
- **No principled threshold** separates "influential" from "not influential" for either family — you can sort
  instances by influence, but deciding where meaningful influence ends (e.g., "only the top 3 of the top 10 are
  really influential") is left to judgment.
- DFBETA specifically requires a parametric model with weights; Cook's distance specifically assumes an MSE-like
  loss, limiting its natural use to regression rather than classification.

## Related

- [[prototypes-and-criticisms]] — nearby but distinct: criticisms flag points a *data summary* fails to
  represent; influential instances flag points that most change a *trained model* — related questions about
  which data deserves scrutiny, answered from different angles
- [[adversarial-examples]] — poisoning attacks are the training-time mirror of test-time adversarial
  perturbation, using the very same influence-function gradients to construct rather than merely measure
  influence
- [[shapley-values]], [[shap]], [[lime]], [[partial-dependence-plot]], [[permutation-feature-importance]] — the
  feature-centric methods this chapter is explicitly contrasted against throughout the book: they hold the model
  fixed and vary input features, where this chapter holds the input fixed and varies the training set
- [[interpretability]] — the clearest realization of the "debugging & audit" driver from Ch. 2, applied to
  training data rather than to input features
