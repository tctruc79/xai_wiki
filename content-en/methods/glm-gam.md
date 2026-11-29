---
title: GLM, GAM and more
category: methods
subcategory: interpretable-model
chapter: 8
status: fleshed-out
tags: [glm, gam, link-function, splines, interaction-effect, additive-model, exponential-family, poisson-regression]
updated: 2026-07-23
---


# GLM, GAM and more

Source: Ch. 8 of the book ([raw](https://christophm.github.io/interpretable-ml-book/extend-lm.html), [original](https://christophm.github.io/interpretable-ml-book/extend-lm.html))

## Core idea

[[linear-regression]]'s strength — modeling the prediction as a plain weighted sum — is exactly what makes it interpretable, and exactly what limits it. Reality routinely violates three of its baked-in assumptions: the outcome given the features may not be Gaussian, features may interact, and a feature's effect on the outcome may not be linear. This chapter is Molnar's tour of the statistics community's fixes for each of these three specific problems — a "Swiss knife" built out of a "simple blade" — chosen so each extension patches exactly one assumption while preserving as much interpretability as possible.

| Problem | Concrete example (Molnar's bike-desire analogy) | Fix |
|---|---|---|
| Outcome isn't Gaussian (counts, probabilities, skewed positive values, time-to-event) | Predicting minutes cycled could yield a negative prediction under a Gaussian assumption | **GLM**: swap in another exponential-family distribution + a link function |
| Features interact | Light rain slightly discourages cycling on average, but during summer rush hour it's *welcome* (fewer fair-weather cyclists) — a purely additive model can't capture this | Add explicit interaction columns (products of features) |
| Feature effect isn't linear | Temperature has roughly linear, positive effect on bike rentals from 0-25°C, then flattens and reverses at higher temperatures | **GAM**: replace $\beta_j x_j$ with a learned smooth function $f_j(x_j)$ (splines), or transform/bin the feature |

## Generalized Linear Models (GLMs)

A GLM keeps the linear predictor (weighted sum) but connects it to the mean of a (possibly non-Gaussian) outcome distribution through a **link function** $g$:

$$g(\mathbb{E}[Y|\mathbf{x}]) = \beta_0+\beta_1x_1+\ldots+\beta_px_p$$

A GLM has three components: the link function $g$, the linear predictor $\mathbf{x}^T\boldsymbol\beta$, and a probability distribution from the **exponential family** that models $Y$'s conditional mean. Plain linear regression is the special case where the distribution is Gaussian and the link is the identity function. [[logistic-regression]] is the special case with a Bernoulli distribution and the logit link. Poisson regression uses a Poisson distribution and the natural-log link — a natural choice whenever the outcome is a count (number of children, number of coffees per day). Each exponential-family distribution has a mathematically-derivable "canonical" link, but the GLM framework lets you pick the link independently of the distribution — sometimes necessary, since a canonical link can produce values outside the distribution's valid domain (e.g. the exponential distribution's canonical link, the negative inverse, can yield negative predictions for a strictly-positive outcome). There's no fixed recipe for choosing a link: domain knowledge about the target, theoretical considerations, and empirical fit all play a role.

### Worked example: predicting daily coffee counts

Molnar simulates 200 days of coffee-drinking data (features: stress 1-10, sleep quality 1-10, work yes/no) where the true count is Poisson-distributed. On 84 of 200 days zero coffees were drunk; the max was 10. Fitting a plain linear model produces nonsensical **negative predicted coffee counts** for some feature combinations — a direct symptom of forcing a Gaussian assumption onto a count outcome. Switching to a Poisson GLM with a log link:

$$\ln(\mathbb{E}[\text{coffee}|\text{str},\text{slp},\text{wrk}]) = \beta_0+\beta_{\text{str}}x_{\text{str}}+\beta_{\text{slp}}x_{\text{slp}}+\beta_{\text{wrk}}x_{\text{wrk}}$$

fixes this immediately, since exponentiating the right side (to undo the log link and interpret the actual expected count) can never go negative. The fitted weights:

| Feature | weight | exp(weight) |
|---|---|---|
| (Intercept) | 0.03 | 1.03 |
| stress | 0.11 | 1.12 |
| sleep | -0.23 | 0.80 |
| workYES | 0.98 | 2.66 |

Because every weight sits inside an exponential, effects are **multiplicative, not additive** — the same pattern seen in [[logistic-regression]]. Reading the table: each extra point of stress multiplies expected coffee count by 1.12; each extra point of sleep quality multiplies it by 0.80; working (vs. not) multiplies it by 2.66. In short: more stress, less sleep, and having to work all push coffee consumption up.

## Interactions

The linear model assumes one feature's effect is the same regardless of every other feature's value — no interactions. Fixing this doesn't require changing the model at all: you add an explicit **interaction column** to the design matrix before fitting. For a numeric feature (e.g. `temp`) interacting with a binary/categorical one (e.g. `workday`), the new column is zero whenever the categorical is at its reference level, and equal to the numeric feature's value otherwise — this lets the model learn a *different slope* for temperature on workdays vs. non-workdays, rather than only a vertically-shifted line. Two categorical features interact via one new column per combination of non-reference categories. Two numerical features interact by simple multiplication of the two columns.

### Worked example: temperature × workday for bike rentals

Refitting the bike model with a `workdayY:temp` interaction term gives a temperature main-effect weight of 74.5 and an interaction weight of -34.4 (95% CI excludes zero, so the interaction is statistically detectable — Molnar flags, though, that day-to-day non-independence in the data makes such CIs only roughly trustworthy). Crucially, the interaction weight **cannot be read in isolation** — "holding all else fixed, increasing the workday-temperature interaction lowers predicted rentals" is nonsensical, because the interaction term only ever changes *together with* the main temperature effect. The correct reading: on non-workdays, temperature's slope is 74.5; on workdays, it's the *sum* of both weights, 74.5 + (-34.4) = 40.1 — temperature still helps, just less steeply, on days people commute regardless of weather. The book's explicit warning here: **always include both main effects and the interaction term** in the model, or risk exactly this kind of misleading read.

This is a purely manual, hand-specified workaround — you decide which pairs of features to cross. [[rulefit]] instead *automatically* mines interaction terms via decision-tree paths, which is the main reason RuleFit exists as a distinct method rather than "just use interaction columns." GA2M (generalized additive models with pairwise interactions) is another automatic-interaction approach the book name-checks in passing.

## Generalized Additive Models (GAMs)

GAMs directly relax the "must be a weighted sum" restriction, replacing each linear term with a flexible function of that one feature:

$$g[\mathbb{E}(Y|\mathbf{x})] = \beta_0 + f_1(x_1) + f_2(x_2) + \ldots + f_p(x_p)$$

The structure is still additive (no interactions unless explicitly modeled), but each $f_j$ can curve — a linear effect is just the special case where $f_j(x_j)=\beta_jx_j$. Each $f_j$ is typically built from **regression splines**: a small set of fixed basis functions (think Lego bricks) combined into one smooth curve, fit with a penalty term that shrinks the curve toward flatness and thereby controls its flexibility (a smoothness hyperparameter usually tuned by cross-validation). Concretely, fitting a GAM on temperature alone replaces the raw `temp` column with several `s(temp).k` spline-basis columns, each instance getting a value on every basis function depending on its own temperature; the model learns one weight per basis column, and the fitted curve is their weighted sum. Splines are typically centered around the mean prediction, so a point on the curve reads as a deviation from average — e.g. "at 0°C, predicted rentals are about 3,000 below average." Interpretation shifts from "read one number" to "look at the fitted curve."

Two simpler, cruder alternatives to full GAM splines:

- **Feature transformation** (e.g. log): replace the raw feature column with a transformed version before fitting a normal linear model. A log transform implies "every 10-fold increase in the feature has the same effect" — interpretation becomes "a one-unit increase in $\ln(x_j)$ raises the prediction by $\beta_j$," which gets more awkward to state plainly once combined with a non-identity GLM link (unless the two transforms happen to cancel, as log and exp do).
- **Feature categorization/binning**: cut the continuous feature into discrete intervals and fit a step function. Molnar explicitly discourages this except when there's a strong specific reason (e.g. matching another study's binning) — it needs more data, is prone to overfitting, and the choice of bin boundaries (equal-width? quantiles? how many?) is arbitrary and rarely well justified.

## Strengths

- **Whatever problem you face with a linear model, an extension probably fixes it** — the extension universe is broad enough to cover almost any specific assumption violation.
- Most of these methods (GAMs included) are **decades old** and enjoy wide **acceptance**, mature software, and deep practitioner experience.
- You retain the ability to **do inference** — confidence intervals, significance tests, prediction intervals — provided the (possibly relaxed) assumptions still hold.
- Together they offer a **smooth interpretability-to-flexibility dial**, rather than a hard jump straight to an opaque model, since opacity typically comes from exactly three sources this family addresses one at a time: lack of sparsity, nonlinear feature treatment, and feature interactions.

## Weaknesses

- The **sheer number of extensions is overwhelming**, and different research communities have independently invented overlapping techniques under different names — genuinely confusing to navigate even for non-beginners.
- Every extension **costs some interpretability**: a non-identity link function complicates weight readouts (multiplicative instead of additive); interactions complicate "holding everything else fixed"; nonlinear/spline effects can no longer be summarized by a single number and instead require inspecting a fitted curve.
- The whole family still **relies on distributional/model assumptions**; if violated, the inferential guarantees (confidence intervals, tests) are invalid, even if predictions still look reasonable.
- Tree-based ensembles (random forest, gradient boosting) **frequently still outperform** even the most sophisticated linear-model extensions on raw predictive accuracy — Molnar notes this from both personal experience and observing Kaggle leaderboard winners.

## A menu of further problems and their standard fixes

The book closes with a "search-engine-ready" list of common violations and what to look up, useful as a map for where this family can be pushed further: non-IID data (repeated measurements) → mixed models / generalized estimating equations; heteroscedastic errors or influential outliers → robust regression; time-to-event outcomes with censoring → survival analysis / Cox regression / parametric survival models; more than two unordered categories → multinomial regression; ordered categorical outcomes (e.g. school grades) → proportional odds models; zero-inflated counts → zero-inflated Poisson / hurdle models; uncertain causal-adjustment set → causal inference / mediation analysis; missing data → multiple imputation; incorporating prior knowledge → Bayesian inference.

## When to reach for it

Start here whenever plain [[linear-regression]] or [[logistic-regression]] underfits for one *specific*, diagnosable reason (wrong outcome distribution, a known interaction, a suspected nonlinearity) — a GLM/GAM extension lets you fix that one thing surgically rather than jumping straight to a black-box model. Check empirically whether the fix earns its keep (does an interaction term actually improve held-out performance versus plain linear regression?). If you need automatically-detected interactions instead of hand-specifying them, look at [[rulefit]] first. As models drift further from pure-linear, lean on model-agnostic tools like [[partial-dependence-plot]] to visualize what's actually being learned.

## Related

- [[linear-regression]] — the base model every extension here patches one assumption of
- [[logistic-regression]] — the GLM special case already covered in its own chapter
- [[rulefit]] — automatic interaction-mining alternative to manually specifying interaction terms
- [[partial-dependence-plot]] — recommended once models move far enough from pure-linear that direct coefficient reading breaks down
- [[methods-overview]] — by-design interpretability branch this whole family belongs to
