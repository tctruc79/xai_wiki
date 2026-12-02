---
title: Accumulated Local Effects (ALE)
category: methods
subcategory: global-agnostic
chapter: 20
status: fleshed-out
tags: [feature-effect, visualization, conditional-distribution, correlated-features, extrapolation]
updated: 2026-12-02
---


# Accumulated Local Effects (ALE)

Source: Ch. 20 of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch20), [original](https://christophm.github.io/interpretable-ml-book/ale.html))

## Why ALE exists

ALE (Apley & Zhu 2020) was designed as an explicit fix for [[partial-dependence-plot]]'s central weakness:
PDP averages predictions over the *marginal* distribution of the other features, which — under correlation —
forces the model to evaluate unrealistic, physically impossible combinations. Molnar's motivating example:
predicting house value from living area and number of rooms, two obviously correlated features. To get the
PDP's value at "living area = 30 m²", *every* house in the dataset — including 10-room mansions — gets its
living area overwritten to 30 m², an absurd house, and the model's prediction on that absurd house still gets
averaged into the curve. ALE instead uses the *conditional* distribution and, critically, accumulates
**differences** in predictions rather than averaging raw prediction levels. This is the single most important
comparison in this whole method cluster, and the book recommends reading the PDP chapter first since ALE is
explicitly framed as its correction.

## The three-way contrast (Molnar's own framing)

| Method | Averages... | Over... | One-line description (book's own phrasing) |
|---|---|---|---|
| PDP | predictions | marginal distribution | "Let me show you what the model predicts on average when each data instance has the value $v$... I ignore whether $v$ makes sense for all data instances." |
| M-Plot | predictions | conditional distribution | "Let me show you what the model predicts on average for data instances that have values close to $v$... The effect could be due to that feature, but also due to correlated features." |
| ALE | *differences* in predictions | conditional distribution | "Let me show you how the model predictions change in a small 'window' of the feature around $v$ for data instances in that window." |

M-Plots (conditional averaging, but without differencing) are a tempting but wrong fix. Continuing the
house-value example: if we average predictions only for houses near 30 m², we avoid the physically-impossible
combinations — but if living area actually has *no* effect and only room count matters, the M-Plot still
shows living area "increasing value," purely because bigger living areas correlate with more rooms. M-Plots
avoid unrealistic data points but **mix the effect of a feature with the effects of everything correlated with
it**. Taking *differences* within a local window is what isolates the feature's pure effect and blocks the
correlated feature's influence from leaking in — subtracting the prediction at the interval's lower edge from
the prediction at its upper edge for the *same* nearby instances cancels out whatever the correlated feature
was contributing, since it stays roughly fixed within a small window.

## Mechanics, step by step

1. Split the feature into intervals using **quantiles** of its distribution, so each interval contains roughly
   the same number of data instances (this bounds the total number of intervals by $n$).
2. Within each interval $k$, for every instance whose actual value falls in it, compute the prediction with
   that instance's feature value replaced by the interval's *upper* edge, minus the prediction with it replaced
   by the interval's *lower* edge. This is a local finite-difference approximation of $\partial\hat{f}/\partial x$
   — literally: "shift the feature up 2 units, shift it down 2 units, see how much the prediction moved" —
   using only instances that already sit near that value, so the "other" feature (e.g. number of rooms) stays
   at a realistic, observed value throughout.
3. Average these differences within the interval — this is the **"Local"** in the name.
4. **Accumulate** the averaged local differences across all intervals up to $x$ — summing interval 1's average
   effect, plus interval 2's, ... up through the interval containing $x$. This is the **"Accumulated"** in the
   name, and it converts a series of local slopes into a single cumulative curve.
5. Center the resulting curve by subtracting its own mean over the data, so the ALE value at any point reads as
   "difference from the average prediction" (an ALE of $-2$ at $x=3$ means: when the feature is 3, the
   prediction is 2 lower than the overall average prediction).

Two-feature (2D) ALE works analogously with grid cells and second-order differences (the four "corner"
predictions $a,b,c,d$ of a cell give a 2nd-order difference of $(d-c)-(b-a)$), and — because main effects are
subtracted out along the way — 2D ALE shows *only* the additional interaction effect, not the combined total
(unlike a 2D PDP, which always bakes the main effects in too). If two features truly don't interact, the 2D ALE
plot is flat/zero everywhere, even if each has a strong 1D effect individually.

Categorical features have no natural order, which ALE needs in order to accumulate directionally. The book's
fix: order categories by similarity, computed as summed per-feature distances across the *other* features —
Kolmogorov-Smirnov distance for numerical features (comparing each category's empirical CDF), and absolute
differences in relative-frequency tables for other categorical features — then collapse the resulting
distance matrix to one dimension via multidimensional scaling. Worked mini-example from the book: to order
"season" categories, compare "spring" vs. "summer" by their temperature KS-distance plus their weather-type
frequency-table distance, repeat for every pair of seasons, then MDS the 4×4 distance matrix into a single
similarity ordering. If a categorical feature already has a natural order (e.g. an education-level scale), just
use that instead of deriving one.

## Worked intuition: the correlation-problem showcase

Molnar's canonical example: two strongly correlated features $X_1, X_2$ and a model that mostly computes
$X_1+X_2$, except it always predicts a fixed odd value (2) whenever $x_1>0.7$ **and** $x_2<0.3$ — a combination
that essentially never occurs in the training data because of the correlation. PDP's curve shows steep,
artificial jumps, because it's forced by its marginal-averaging procedure to evaluate that "weird," physically
implausible region for every grid point. ALE's curve stays smooth and linear, because its conditional,
windowed evaluation only ever touches predictions near where data actually lives — it correctly ignores the
extrapolation region the model was never trained on. The book is careful to note this is a genuine judgment
call, not automatically "ALE is right, PDP is wrong": if you expect future data might actually land in that
weird region (distribution shift), the PDP's inclusion of it becomes relevant information rather than noise —
but that should be a conscious choice, not an accidental side-effect of which method you happened to pick.

## Worked examples on the book's real datasets

- **Bike rentals**: ALE confirms increasing wind speed lowers predicted rentals, and bad weather situations
  strongly lower them — both align with domain intuition. The 2D ALE of humidity × temperature reveals a
  genuine interaction: cold **and** humid weather together push predictions up *more* than the sum of the two
  main effects alone (a positive second-order effect on top of two features whose main effects are each
  negative individually) — visible only because 2D ALE isolates the *additional* interaction, not the
  confounded total.
- **Penguins**: ALE for body mass on P(female) roughly matches the corresponding PDP, but subsetting by species
  again reveals a clear species-specific cutoff mass above which the model shifts toward predicting male —
  echoing the same "aggregate hides subgroup structure" lesson from the PDP chapter.

## Strengths

- **Unbiased under correlation** — the headline advantage over PDP; the whole design is built to sidestep the
  extrapolation problem.
- **Faster**: $O(n)$, since the number of intervals is capped by the number of instances (one instance per
  interval, worst case), vs. PDP's $O(n \times \text{grid points})$ — for 20 grid points, PDP needs roughly 20×
  more predictions than ALE's worst case.
- **Clear local interpretation**, centered at zero: the value at each point is the difference from the mean
  prediction.
- **2D ALE isolates pure interaction** — if two features don't interact, the plot is flat.
- **Composable / valid decomposition**: ALE plots sum (intercept + 1D + 2D + ...) back to the original
  prediction function — a genuine [[functional-decomposition]], unlike raw PDP, with a "pseudo-orthogonality"
  property (applying the same ALE operator twice is a no-op; applying two *different* feature-set operators in
  sequence annihilates to zero) that Apley & Zhu argue is actually more desirable than strict orthogonality
  because it avoids entangling marginal effects.
- Estimable hierarchically without needing the joint distribution of the features (2D ALE for features 1,2
  only needs the two 1D ALEs plus the intercept, not a joint density estimate).
- In most realistic situations — where features are correlated to *some* degree — Molnar states he'd generally
  prefer ALE over PDP.

## Weaknesses

- **Only locally interpretable across the curve.** The smooth, continuous-looking curve is stitched from
  intervals built out of *different underlying instances* — "moving along the curve" is not literally "what
  would happen to one instance if we changed its feature value," the way a naive reading might suggest.
- **Can disagree with linear-regression coefficients** when features interact and correlate — Grömping (2020)
  showed that for $\hat f(x) = \beta_0+\beta_1x_1+\beta_2x_2+\beta_3x_1x_2$ with correlated $x_1,x_2$, the 1D
  ALE curves come out slightly curved rather than straight lines, because ALE attributes part of the
  interaction differently than the raw regression coefficients do. Not wrong, just a different (arguably more
  honest) attribution — but genuinely counter-intuitive the first time you see it.
- **Shakiness vs. oversmoothing trade-off** in choosing interval count: too many intervals → jagged, unstable
  curve; too few → smoothed-out, hidden complexity. No universally correct number, though Gkolemis et al.
  (2023) proposed an automated adaptive bin-splitting approach that progressively grows bins only as long as
  the local effect inside stays roughly constant.
- **No ICE-curve analogue** — heterogeneity of effect within an interval is invisible, unlike PDP where ICE
  curves can reveal fanning/crossing behavior.
- **2D ALE's stability varies across the feature space** in a way that isn't visualized: each grid cell is
  estimated from a different (and under correlation, sometimes very small) number of instances, so some regions
  of a 2D ALE heatmap are far noisier estimates than others, with no visual cue to warn you.
- **2D plots require holding main effects in mind** — it's tempting to read a 2D ALE heatmap as the *total*
  combined effect, but it's only the *additional* interaction effect on top of the (separately plotted) main
  effects; integrating the main effects back in gives the total effect but can then look misleadingly complex
  even when there's actually no interaction (since it's just the product/sum of two independent main-effect
  shapes).
- **More complex to implement and explain** than PDP.
- **Interpretation still strains under very strong correlation**, even though the estimate itself isn't biased:
  if two features are almost perfectly correlated, it may simply not make sense to talk about changing one
  while holding the other fixed at all — a general problem of strong correlation, not specific to ALE.
- Categorical-feature ordering adds an extra estimation step (and choice) that PDP doesn't need.

## Rule of thumb (from the book)

Use PDP if features are uncorrelated (simpler, and it comes with ICE curves for free). If correlated but PDP
and ALE happen to show similar curves, prefer PDP for its simpler interpretation. If correlated and they
genuinely disagree, trust ALE. Producing both plots side by side is cheap and gives you exactly the diagnostic
you need for this decision.

## Software

R: the original author's `ALEPlot` package, and `iml`. Python: `effector`, `ALEPython`, `Alibi`, PiML.

## Related

- [[partial-dependence-plot]] — the method ALE was built to fix; read together, this pairing is the
  correlation-robustness debate in miniature
- [[individual-conditional-expectation]] — PDP's per-instance companion; ALE has no direct equivalent
- [[functional-decomposition]] — ALE is the pseudo-orthogonal decomposition Molnar recommends in practice;
  discussed there alongside functional ANOVA and generalized functional ANOVA
- [[feature-interaction]] — the H-statistic is PDP-based; 2D ALE is an alternative, correlation-robust way to
  see and isolate interaction shape
- [[adversarial-examples]] — the book explicitly links PDP's extrapolation failure to the same "leaving the
  data distribution" phenomenon that lets adversarial examples fool models
- [[pdp-ice-ale]] — comparison page: PDP vs ICE vs ALE, and when to use which
