---
title: Logistic Regression
category: methods
subcategory: interpretable-model
chapter: 7
status: fleshed-out
tags: [linear-model, classification, log-odds, sigmoid, glm, odds-ratio, complete-separation]
updated: 2026-07-23
---


# Logistic Regression

Source: Ch. 7 of the book ([raw](https://christophm.github.io/interpretable-ml-book/logistic.html), [original](https://christophm.github.io/interpretable-ml-book/logistic.html))

## Why not just use linear regression for classification?

Labeling classes 0/1 and fitting plain [[linear-regression]] technically runs — most software will happily spit out weights — but it breaks in several concrete ways. The fitted line simply interpolates between the 0/1-coded points rather than producing anything you can read as a probability, and it also **extrapolates**: predictions can land below 0 or above 1, so there's no principled, stable decision threshold (Molnar's tumor-size example: adding just two extra data points to a linear fit can shift the whole regression line enough that a previously-fine 0.5 cutoff becomes meaningless). It also fails to generalize past two classes — labeling a third class "2" imposes an arbitrary numeric ordering and distance structure onto categories that may have no natural order, so a feature's positive weight would spuriously push predictions toward whichever class happened to get the higher number.

Logistic regression fixes all of this by squeezing the linear equation through the **logistic (sigmoid) function**, $\text{logistic}(z) = \frac{1}{1+\exp(-z)}$, which maps any real input to (0, 1) (outputs exactly 0.5 at input 0):

$$\mathbb{P}(Y=1) = \text{logistic}(\mathbf{x}^T\boldsymbol{\beta}) = \frac{1}{1+\exp(-(\beta_0+\beta_1x_1+\ldots+\beta_px_p))}$$

Refit on the same tumor-size data, the logistic curve fits far better and stays robust even with added outlier points — the 0.5 threshold keeps working. This is the earliest and clearest example in the book of the **GLM** pattern generalized in [[glm-gam]]: keep the weighted sum ("linear predictor"), but pass it through a nonlinear **link function** (here, the logit) that maps it onto a model-appropriate range — probabilities in this case.

## Interpretation: log-odds and odds ratios

Rearranging the equation so only the linear term is on the right shows logistic regression is really a *linear model for the log-odds*:

$$\ln\left(\frac{\mathbb{P}(Y=1)}{1-\mathbb{P}(Y=1)}\right) = \beta_0+\beta_1x_1+\ldots+\beta_px_p$$

The term inside $\ln(\cdot)$ — probability of the event divided by probability of no event — is called the **odds**; wrapped in the logarithm, it's the **log-odds**. This is technically a clean linear model, just on a scale (log-odds) that's hard to reason about directly.

Deriving the effect of a one-unit increase in $x_j$: exponentiate both sides to get $\text{odds} = \exp(\beta_0+\ldots+\beta_px_p)$, then take the ratio of odds after vs. before incrementing $x_j$ by 1. Because $\exp(a)/\exp(b)=\exp(a-b)$, every other term cancels and you're left with:

$$\frac{\text{odds}_{x_j+1}}{\text{odds}_{x_j}} = \exp(\beta_j)$$

So a one-unit increase in $x_j$ multiplies the **odds** by $\exp(\beta_j)$ — it does **not** shift the probability by a constant amount, since probability is a nonlinear (sigmoid) function of the linear predictor. This multiplicative-vs-additive distinction is the single biggest interpretive difference from plain [[linear-regression]]: an odds ratio of 2 always means "twice as likely" regardless of the starting point, whereas the corresponding *probability* shift varies depending on the baseline probability you start from. Concretely, a log-odds weight of 0.7 multiplies the odds by $\exp(0.7)\approx 2$ — if the odds were 2 (i.e. $Y=1$ twice as likely as $Y=0$), they become roughly 4. In practice almost everyone reports the **odds ratio** $\exp(\beta_j)$ rather than the raw log-odds weight, since reasoning about actual odds requires fixing every other feature's value (only meaningful for a specific instance), and reasoning in $\ln$-space is unintuitive.

Feature-type interpretation otherwise mirrors [[linear-regression]] — numerical, binary, multi-level categorical, intercept — just always phrased multiplicatively:

- **Numerical feature**: a one-unit increase in $x_j$ multiplies the odds by $\exp(\beta_j)$.
- **Binary feature**: switching from the reference category to the other multiplies the odds by $\exp(\beta_j)$.
- **Categorical (L levels)**: one-hot to L-1 columns exactly as in linear regression; each category's interpretation reduces to the binary case above, versus the reference (L-th) category.
- **Intercept $\beta_0$**: with all numerics at 0 and categoricals at their reference level, the estimated odds are $\exp(\beta_0)$ — again usually not a meaningful instance to interpret, unless features are standardized.

### Worked example: penguin sex classification

Molnar predicts whether a Chinstrap penguin is female from body measurements, including `chonkiness` (a discretized body-mass feature: `Smol_Penguin`, `Regular_Penguin`, `Absolute_Unit`):

| Feature | Weight | Odds ratio |
|---|---|---|
| (Intercept) | 95.86 | ~4.3×10⁴¹ |
| bill_depth_mm | -2.06 | 0.13 |
| bill_length_mm | -0.53 | 0.59 |
| flipper_length_mm | -0.16 | 0.85 |
| chonkinessRegular_Penguin | 0.65 | 1.92 |
| chonkinessAbsolute_Unit | -0.84 | 0.43 |

Numerical feature reading: each 1mm increase in bill length multiplies the odds of being female (vs. male) by 0.59, all else fixed. Categorical reading: a "Regular" penguin has 1.92× the odds of being female versus a "Smol" (reference) penguin; an "Absolute Unit" penguin has 0.43× the odds versus a "Smol" penguin — again, all else fixed. The intercept's absurdly large odds ratio is a direct symptom of an unrealistic reference instance: a penguin with bill length, bill depth, and flipper length all at literally zero. Standardizing the features would make the intercept meaningful; otherwise it's safe to ignore.

## Strengths

- Outputs **calibratable probabilities**, not just hard labels — a real advantage over classifiers that only emit a class, since knowing an instance is 99% likely vs. 51% likely matters. (Worth explicitly checking whether the probabilities are actually calibrated — does 60% really mean 60%.)
- Extends to **multi-class** classification.
- Inherits [[linear-regression]]'s estimation simplicity, wide software support, and decades of collective practitioner experience.

## Weaknesses

- Same expressiveness ceiling as [[linear-regression]]: **interactions must be added manually**, and other model families frequently win on predictive performance.
- The **multiplicative** weight interpretation is less intuitive than linear regression's additive one — reasoning in odds, let alone log-odds, doesn't come naturally.
- **Complete separation**: if some feature (or combination) perfectly separates the two classes, the corresponding weight never converges — the optimal weight is literally infinite, so training fails. Ironically this happens exactly when a feature is *maximally* useful; it's a purely technical failure mode with no analogue in plain linear regression, and no different than saying "if a rule perfectly classifies your data, you don't need machine learning." Resolved by weight penalization (e.g. an L2/L1 penalty) or by introducing a Bayesian prior over the weights.

To interpret the model on the *probability* scale directly (rather than odds), or when the linear log-odds form is too restrictive, fall back to model-agnostic tools like [[partial-dependence-plot]].

## Related

- [[linear-regression]] — the base model this extends via the logistic link function
- [[glm-gam]] — logistic regression is one specific GLM (Bernoulli distribution + logit link); Ch. 8 generalizes the pattern
- [[partial-dependence-plot]] — recommended when you want probability-scale (not odds-scale) effect curves
- [[methods-overview]] — by-design interpretability taxonomy this model belongs to
- [[rulefit]] — reuses this same linear/logistic backbone for classification tasks, adding mined decision rules
