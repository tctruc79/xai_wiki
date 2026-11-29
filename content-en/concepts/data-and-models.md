---
title: Data and Models
category: concepts
chapter: 5
status: fleshed-out
tags: [bike-rentals, palmer-penguins, simpsons-paradox, mutual-information]
updated: 2026-07-23
---


# Data and Models

Source: Ch. 5 of the book ([raw](https://christophm.github.io/interpretable-ml-book/data.html), [original](https://christophm.github.io/interpretable-ml-book/data.html))

A reference chapter: it introduces the two datasets and model families reused throughout every method chapter
in the book, so it's worth knowing as background context rather than as a concept in its own right — but it
also smuggles in two genuinely transferable analytical ideas worth internalizing on their own.

## Bike rentals (regression)

The first running example is a daily bike-rental count dataset from Capital Bikeshare in Washington, D.C.,
augmented with weather and seasonal data by Fanaee-T and Gama (2014) and available via the UCI Machine
Learning Repository. After cleanup (728 days remain, after dropping one day with an implausible 0% humidity
reading and the first two days for missing lagged-count data), the columns are: total rental count (`cnt`,
the regression target, covering both casual and registered riders), season, a holiday indicator, a workday
indicator, a coarse weather category (Good / Misty / Bad), temperature in °C, relative humidity, wind speed,
and the rental count from two days prior (`cnt_2d_bfr`).

Molnar frames the prediction task with a deliberate simplification for teaching purposes: he treats the
weather columns as if they were forecasts (they're actually historical observations), so the task reads as
"predict tomorrow's rental count from tomorrow's weather forecast, seasonal information, and how many bikes
were rented yesterday." Four model types were trained on a 2/3-train, 1/3-test split: a support vector machine
(SVM), random forest, linear regression, and a single CART decision tree. On held-out RMSE/MAE, the ranking was
SVM (RMSE 852) best, random forest (883) close behind, linear regression (948) noticeably worse, and the
single decision tree (1056) trailing well behind all three — a spread worth remembering when reading later
method chapters, since several of them show what interpretation looks like on this same model even though the
model's own predictive quality varies a lot.

Because several interpretation methods behave differently under correlated inputs, the chapter front-loads a
feature-dependence analysis: Pearson correlation among the numeric features shows only one substantial
pairwise correlation (0.60, between temperature and the two-days-prior count) — everything else is fairly
weak. To catch non-linear or categorical dependence that Pearson correlation would miss, Molnar adds
**normalized mutual information (NMI)**, computed by discretizing continuous features into bins (bin count set
by the Freedman-Diaconis rule) and measuring how much knowing one feature's bin reduces uncertainty about the
other's. NMI ranges roughly 0 (independent) to 1 (fully dependent), but Molnar flags a real caveat: NMI is
biased upward for features with many categories or bins, so a high NMI for a high-cardinality feature should
be trusted less than the same NMI for a coarser one — which is why he uses NMI alongside correlation and raw
pair plots rather than as a standalone replacement for either. For the bike data, the NMI analysis mostly
confirms the correlation picture (season shares information with both temperature and the lagged count, which
isn't surprising) and the pair plots show mostly linear dependence patterns among the numeric features — i.e.,
for this particular dataset, correlation happens to be a reasonably trustworthy summary of dependence.

## Palmer penguins (classification)

The second running example is the Palmer Penguins dataset (Gorman, Williams, and Fraser 2014; distributed via
the `palmerpenguins` R package, Horst, Hill, and Gorman 2020): 333 penguins (after dropping 11 rows with
missing values) from the Palmer Archipelago in Antarctica, with species (Chinstrap, Gentoo, or Adelie), body
mass, bill length, bill depth, flipper length, and sex. Following the original study, Molnar's classification
target is **sex** (male/female) predicted from the body measurements, not species — species instead becomes a
feature (or a stratifying variable, depending on the model).

Three models were compared with the same 2/3-train, 1/3-test split, evaluated on log loss and accuracy. The
best performer was logistic regression fit *separately per species* — effectively three small models whose
performance is then pooled — mirroring the approach Gorman, Williams, and Fraser used in their original paper
(log loss 0.16, accuracy 0.93). A random forest treating species as an ordinary input feature came close
behind (0.19, 0.92), while a single decision tree, also given species as an ordinary feature, did noticeably
worse (log loss 1.23, accuracy 0.86) — species interacts with the other measurements in a way a single tree
apparently struggled to carve up cleanly. This species-as-stratifying-variable-vs-species-as-feature choice
recurs later in the chapter's own discussion, and is a genuinely common real-world tension: whenever data
instances belong to a natural grouping (penguins by species, sales by store, lab samples by batch), you have
to decide whether to fit separate models per group or fold the group identity in as just another feature.

Pearson correlations among the numeric penguin features are considerably stronger than in the bike data —
notably flipper length and body mass at 0.87, bill length and flipper length at 0.65, and bill depth and body
mass at −0.47 — which already signals that these features are far from independent. But the more interesting
finding comes from comparing correlation against NMI: body mass and bill depth show a much lower linear
correlation (−0.47) than the NMI analysis would suggest, given that body mass and flipper length have similar
NMI to body mass and bill depth despite very different correlation coefficients. The explanation is
**Simpson's paradox**: within each of the three species, body mass and bill depth are *positively* correlated,
but pooling all three species together *reverses* the sign to negative, because Gentoo penguins are both
heavier and have shallower bills than the other two species — the species-level grouping variable is doing all
the work, and averaging over it inverts the relationship rather than merely diluting it. Linear correlation
computed on the pooled data therefore actively misleads here, while mutual information — which doesn't assume
a single global linear trend — is more robust to exactly this failure mode.

## Two ideas worth generalizing beyond this chapter

**Correlation checking before interpretation.** Molnar's front-loaded dependence analysis for both datasets
isn't incidental — several interpretation methods covered later (notably [[permutation-feature-importance|PFI]]
and [[partial-dependence-plot|PDP]]) give misleading results specifically when features are correlated, so you
need to know the dependency structure of your data *before* trusting a feature-effect or feature-importance
plot computed on it. The practical habit worth carrying forward: use correlation, NMI, and raw pair plots
together, since each catches something the others miss (correlation misses non-linear dependence; NMI is
biased upward by high cardinality; pair plots require actually looking rather than reading off one number).

**Simpson's paradox as a standing caution.** The penguins example is a concrete, memorable instance of a
general risk: any global method that reports a single dataset-wide number or curve can hide, or actively
invert, the true relationship within subgroups if it pools over a latent grouping variable (species, store ID,
cohort, batch...). This is directly relevant to [[feature-interaction]] (a formal way to detect exactly this
kind of subgroup-dependent effect) and to reading [[partial-dependence-plot|PDP]] curves specifically, since a
PDP is by construction an average over such subgroups and can therefore smooth away — or even flip the sign
of — a relationship that only really holds within one segment of the data.

## Related
- [[methods-overview]] — every branch of the taxonomy gets demonstrated on these two datasets
- [[permutation-feature-importance]] — sensitive to the correlation structure surfaced here
- [[partial-dependence-plot]] — averages over subgroups; can mask a Simpson's-paradox-like reversal
- [[feature-interaction]] — a formal way to detect the kind of subgroup-dependent effect Simpson's paradox exemplifies
- [[decision-tree]] — the model family that performed worst on both running datasets here
