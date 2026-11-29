---
title: Linear Regression
category: methods
subcategory: interpretable-model
chapter: 6
status: fleshed-out
tags: [linear-model, regression, weighted-sum, additivity, sparsity, lasso, odds-ratio, link-function]
updated: 2026-07-23
---


# Linear Regression

Source: Ch. 6 of the book ([raw](https://christophm.github.io/interpretable-ml-book/limo.html), [original](https://christophm.github.io/interpretable-ml-book/limo.html))

## Core idea

A linear model predicts the target as a weighted sum of the features. For a single instance $i$:

$$y = \beta_0 + \beta_1 x_1 + \ldots + \beta_p x_p + \epsilon$$

Each $\beta_j$ ($j=1,\ldots,p$) is a learned feature weight; $\beta_0$, the **intercept**, is the weight attached to an implicit "always-1" feature; $\epsilon$ is the error the model still makes, assumed Gaussian (errors in both directions, many small, few large). Weights are found by ordinary least squares (OLS) — minimizing the sum of squared differences between actual and predicted outcomes — which has a closed-form solution and is guaranteed optimal given the model's assumptions hold. Molnar considers linearity itself the model's single biggest strength: it makes the estimation simple and, more importantly, gives an interpretation *on a modular level* — read each weight in isolation. That's why linear models (and relatives) remain the default in medicine, sociology, psychology, and other quantitative fields where you must not just predict an outcome but also quantify, say, a drug's effect while controlling for sex and age in a way a human can audit. This is the first and most literal instance of the book's **by-design** interpretability branch (see [[methods-overview]]): the model *is* the explanation, no post-hoc layer required.

Estimated weights come with **confidence intervals** — e.g. a 95% CI of [1, 3] for a weight of 2 means: repeat the estimation on 100 freshly sampled datasets, and about 95 of the resulting intervals would contain the true weight, *provided the linear model is the correct model for the data*. That proviso is doing a lot of work — see Assumptions below.

## Assumptions

Confidence intervals, significance tests, and other inferential extras are only valid if the data roughly satisfies six assumptions. You don't need any of them just to fit the model and read off the weights — only to trust the statistical machinery layered on top.

- **Linearity** — the prediction must be a linear combination of the features. This is simultaneously the model's greatest strength (modular, additive, easy to describe) and its sharpest limitation: any suspected nonlinearity or interaction has to be hand-added (interaction terms, regression splines — see [[glm-gam]]).
- **Normality** — the outcome given the features is assumed Gaussian. Violate this and the estimated confidence intervals become invalid (even though point predictions may still be fine).
- **Homoscedasticity** (constant variance) — the error variance is assumed constant across the whole feature space. Molnar's house-price example: if your average prediction error is €50,000, homoscedasticity assumes that's just as true for €40,000 houses as €1,000,000 houses — which is unreasonable (it would imply houses could have negative prices). In reality error variance often *grows* with the outcome's scale.
- **Independence** — each instance is assumed independent of every other. Repeated measurements (e.g. multiple blood tests per patient) violate this; you'd need mixed-effect models or GEEs instead, or risk drawing wrong conclusions from a plain linear model.
- **Fixed features** — inputs are treated as given constants, free of measurement error. Unrealistic, but the alternative (fitting full measurement-error models) is usually not worth the complexity.
- **Absence of multicollinearity** — strongly correlated features break weight estimation, because the model can no longer tell which of two correlated features to credit for a shared effect.

## Interpreting coefficients

| Feature type | Interpretation of $\beta_j$ |
|---|---|
| Numerical | Increasing $x_j$ by one unit changes the prediction by $\beta_j$, all other features held fixed. |
| Binary | The feature has a reference category (e.g. "no garden," encoded 0); switching to the other category changes the prediction by $\beta_j$. |
| Categorical (L levels) | One-hot encode into L-1 columns (the L-th is redundant — if all L-1 dummies are 0, the instance is in category L by elimination). Each $\beta_j$ is the effect of that category versus the reference. |
| Intercept $\beta_0$ | The prediction when all numeric features = 0 and all categoricals sit at their reference level — the weight of the implicit "always-1" feature. Usually meaningless (an all-zero instance rarely exists) unless features are mean-centered, in which case $\beta_0$ is the predicted outcome for an "average" instance. |

**Model fit** is summarized by $R^2 = 1 - SSE/SST$, where $SSE = \sum_i (y^{(i)} - \hat y^{(i)})^2$ is the remaining (unexplained) variance and $SST = \sum_i (y^{(i)} - \bar y)^2$ is the total variance of the outcome. $R^2$ ranges roughly 0 (no explanatory power) to 1 (perfect fit), and can even go negative if the model fits worse than just predicting the mean. Because raw $R^2$ mechanically increases with every added feature (even pure noise), always use **adjusted $R^2$**: $\bar R^2 = 1-(1-R^2)\frac{n-1}{n-p-1}$, which penalizes for the number of features $p$ relative to the number of instances $n$. A model with very low (adjusted) $R^2$ isn't worth interpreting at all — the weights wouldn't mean much if the model barely explains the data.

**Feature importance** can be read off the absolute **t-statistic**: $t_{\hat\beta_j} = \hat\beta_j / SE(\hat\beta_j)$, the weight scaled by its own standard error. Importance rises with the weight's size and falls with its uncertainty — both matches intuition.

### Worked example: bike rentals

Molnar's running example predicts daily bike rental counts from weather/calendar features. A fitted table of weights (abbreviated):

| Feature | Weight | SE | \|t\| |
|---|---|---|---|
| (Intercept) | 2742.4 | 339.0 | 8.1 |
| seasonFALL | 636.9 | 152.7 | 4.2 |
| workdayY | 242.0 | 101.9 | 2.4 |
| weatherMISTY | -345.3 | 120.2 | 2.9 |
| weatherBAD | -1804.1 | 306.0 | 5.9 |
| temp | 51.0 | 10.3 | 5.0 |
| hum | -21.7 | 4.5 | 4.8 |
| windspeed | -46.5 | 9.5 | 4.9 |
| cnt_2d_bfr (recent count) | 0.6 | 0.0 | 19.3 |

Reading a numerical weight: a 1°C increase in temperature raises the predicted count by 51.0, all else fixed. Reading a categorical weight: bad weather (vs. good) lowers the predicted count by 1804.1; misty weather lowers it by 345.3 — both relative to the "good weather" reference, all else fixed. Every interpretation carries the "all else fixed" footnote, which follows directly from additivity: since all per-feature effects (weight × value) combine with a plus sign, additivity *isolates* each feature's contribution from the others — but it also means the interpretation ignores the joint feature distribution. Increasing one feature while literally holding all others fixed can describe an unrealistic combination (e.g. more rooms without a bigger house).

## Weight plot and effect plot

Two visualizations make the fitted model human-scannable.

The **weight plot** shows each coefficient as a point with its 95% CI as a line, one row per feature. It reveals things like: bad weather has a strong negative effect; summer's weight might be positive but its CI straddles 0, meaning no significant *additional* effect beyond what's already captured by temperature. Caveat: weights aren't comparable across features measured on different scales (temperature's weight reflects a 1°C change; a categorical weight reflects a whole-category swap) — multiplying a feature by 1000 (kg→g) shrinks its weight by the same factor, purely mechanically. Standardizing features (mean 0, SD 1) before fitting makes weights more comparable.

The **effect plot** fixes this by plotting $\text{effect}_j^{(i)} = w_j \cdot x_j^{(i)}$ — weight times the actual feature value for each instance — visualized as boxplots (one box per feature, showing the IQR, median line, and outliers beyond 1.5×IQR). Because effects are now on the outcome's own scale, they're directly comparable across features. In the bike data, temperature and the recent-count feature contribute the widest, largest boxplots — the biggest swings in prediction. For a negative-weight feature like windspeed, instances with a large *positive* effect are the ones with a *low* wind feature value. Effect plots can also explain a single prediction: overlay one instance's per-feature effects as crosses on the population boxplots. Molnar's instance 6 (winter, misty, 0°C, low recent count) predicts only 1238 bikes versus an average prediction of 4452 — the effect plot shows why: its temperature effect and recent-count effect are both unusually low compared to the rest of the data.

## Encoding categorical features

The book walks through three encodings for a categorical feature with levels A, B, C (illustrated on the vector A, A, B, C):

- **Treatment coding** (the default): weight per category = difference in prediction vs. the reference category (A); intercept = mean of the reference category. Design matrix uses L-1 dummy columns.
- **Effect coding**: weight per category = difference vs. the *overall mean* (not the reference category); intercept = overall mean; the reference category's own effect is $-(\beta_1+\beta_2)$, recovered by subtracting the others.
- **Dummy coding**: intercept is omitted; each column's weight is directly the mean $y$ for that category. Avoids multicollinearity by dropping the intercept instead of a category.

The choice of encoding changes what each weight literally means but not the model's predictions — it's worth checking a table like this before reading someone else's coefficient table.

## Sparsity: Lasso and alternatives

With hundreds or thousands of features, interpretability collapses — and you may not even be able to fit a standard model if there are more features than instances. **Lasso** ("least absolute shrinkage and selection operator") fixes this by adding an L1 penalty to the OLS objective:

$$\min_{\boldsymbol\beta} \left(\frac1n\sum_i (y^{(i)} - \mathbf{x}^{(i)T}\boldsymbol\beta)^2 + \lambda\|\boldsymbol\beta\|_1\right)$$

The L1 norm (unlike L2/ridge) drives many weights to *exactly* zero rather than merely shrinking them, so $\lambda$ becomes a dial: larger $\lambda$ → fewer non-zero features → more interpretable but possibly worse-fitting model. $\lambda$ is usually tuned by cross-validation, but can equally be treated as a user-chosen interpretability target. In Molnar's bike example, forcing exactly 2 non-zero features selects `temp` (weight 22.45) and the recent-count feature `cnt_2d_bfr` (weight 0.48); loosening to 5 features adds `seasonWINTER`, `weatherBAD`, and `hum`, and — notably — the weights on `temp` and `cnt_2d_bfr` *change* between the two fits, because a smaller $\lambda$ penalizes already-included features less. Lasso also extends directly to [[logistic-regression]].

Non-Lasso alternatives for sparsity: manual/expert feature selection (not automatable, needs a domain expert); univariate selection (e.g. correlation-threshold screening — but misses features that only become predictive after conditioning on others); and step-wise forward selection (start empty, greedily add the best feature each round) or backward selection (start full, greedily remove the least costly feature each round). Molnar recommends Lasso over all of these because it's automatable, considers all features jointly, and gives a single tunable knob.

## Strengths

- Modeling the prediction as a **weighted sum** makes the mechanism transparent, and Lasso keeps the number of active features small.
- Widespread **acceptance** for both prediction and statistical inference, with a large body of collective expertise, teaching material, and mature software (R, Python, Java, Julia, Scala, JavaScript...).
- A **mathematical guarantee** of finding the optimal weights (given the assumptions hold), plus confidence intervals, significance tests, and a large body of established statistical theory.
- Many **extensions** exist that patch specific weaknesses without abandoning the linear-model family (see [[glm-gam]]).
- Linear models **can produce truthful explanations** — as long as the linear equation is actually a good approximation of the true feature-outcome relationship. The more real-world nonlinearity/interaction there is, the less truthful the explanation becomes.

## Weaknesses

- Strictly **linear**: every nonlinearity or interaction must be hand-crafted as an explicit input feature.
- Often **weaker predictive performance** than more flexible models, since real relationships are rarely this simple.
- Weight interpretation **can be unintuitive** under correlated features: a feature positively correlated with the outcome can still get a *negative* weight once another correlated feature is in the model, because the linear model attributes shared variance in whichever way minimizes squared error — and with near-perfect correlation, no unique solution exists at all (Molnar's example: house size and room count).
- Judged against the book's own "good explanation" checklist (see [[interpretability]]): linear-model explanations are **contrastive**, but the implicit reference point (all numerical features at 0, categoricals at their reference level) is usually an artificial, meaningless instance — unless features are mean-centered and categoricals effect-coded, in which case the reference becomes the "mean instance," which is more plausible. And by default, linear models are **not selective** — every feature gets a weight, even irrelevant ones, unlike sparse rule-based alternatives. See [[fidelity]] for why a technically correct weight doesn't automatically make a *good* explanation.

## When to reach for it

Default choice whenever a roughly-additive, roughly-linear relationship is plausible and statistical inference (CIs, hypothesis tests) matters as much as raw prediction. When assumptions are badly violated in one specific, diagnosable way, move to [[logistic-regression]] (binary/categorical outcomes) or [[glm-gam]] (other distributions, interactions, nonlinearities) before abandoning the by-design family entirely for tree/rule-based models ([[decision-tree]], [[decision-rules]], [[rulefit]]).

## Related

- [[logistic-regression]] — the classification-specific extension (Ch. 7)
- [[glm-gam]] — generalizes link function, distribution, and nonlinearity (Ch. 8)
- [[rulefit]] — bolts automatically-mined decision rules onto this same linear/Lasso framework
- [[methods-overview]] — where "by design" sits in the book's taxonomy vs. post-hoc methods
- [[interpretability]] / [[fidelity]] — what makes an explanation "good," and why weights alone don't guarantee it
- [[partial-dependence-plot]] — the model-agnostic way to visualize effects once you leave the pure-linear setting
