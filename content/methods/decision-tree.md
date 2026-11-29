---
title: Decision Tree
category: methods
subcategory: interpretable-model
chapter: 9
status: fleshed-out
tags: [cart, tree-structure, recursive-partitioning, feature-importance, contrastive-explanation, gini-index]
updated: 2026-07-23
---


# Decision Tree

Source: Ch. 9 of the book ([raw](https://christophm.github.io/interpretable-ml-book/tree.html), [original](https://christophm.github.io/interpretable-ml-book/tree.html))

## Core idea

Plain [[linear-regression]] and [[logistic-regression]] fail whenever features interact or the feature-outcome relationship is nonlinear. Decision trees handle both by splitting the data recursively on feature thresholds, producing disjoint subsets — **leaf** (terminal) nodes and intermediate **internal/split** nodes — with each leaf predicting the average training-data outcome inside it:

$$\hat{f}(\mathbf{x}) = \sum_{m=1}^M c_m \, I\{\mathbf{x} \in R_m\}$$

Every instance falls into exactly one leaf $R_m$; $I\{\cdot\}$ is the indicator function (1 if the instance is in that region, 0 otherwise); $c_m$ is the mean outcome of the training instances that landed in $R_m$. Different tree algorithms vary in split arity, split-selection criterion, stopping rule, and how leaf predictions are computed — but **CART** (classification and regression trees) is the dominant algorithm and the book's running example. CART greedily picks, at each node, the feature and cutoff that most reduces the **variance** of $y$ (regression) or the **Gini index** of the class distribution (classification) in the two resulting child nodes; for categorical features it searches over different groupings of categories rather than a numeric threshold. The recursive search continues in both children until a stopping criterion is hit — commonly a minimum number of instances required before splitting, or a minimum leaf size. Variance/Gini are minimized when instances within a node share very similar $y$-values, so the best cutoff makes the two children as *different* from each other as possible with respect to the outcome.

This is a genuinely different paradigm from the linear-model family in [[linear-regression]]/[[logistic-regression]]/[[glm-gam]]: instead of one global additive equation, the model *is* a nested set of IF-THEN partitions — the direct structural ancestor of [[decision-rules]] (a rule is exactly a root-to-leaf path) and [[rulefit]] (which mines exactly these paths at ensemble scale).

## Interpretation

Follow the path from root to leaf; every edge along the way is joined by AND.

> *Interpretation template*: "IF $x_j$ [smaller/bigger] than $c$ AND ... THEN predicted outcome = mean $y$ of that leaf."

**Feature importance**: for each feature, sum the variance/Gini reduction across every split that used it, then rescale so the total is 100 — each feature's importance reads as its share of the overall reduction. Caveat: this Gini-based importance is **biased toward high-cardinality/numeric features** (Strobl et al. 2008) simply because they offer more candidate split points to be greedily chosen from; the book recommends [[permutation-feature-importance]] as the more trustworthy alternative.

**Tree decomposition**: an individual prediction can be explained as an additive path contribution, one term per split. Start at the root's mean outcome $\bar y$, then add or subtract a contribution at every split along the instance's path down to its leaf:

$$\hat{f}(\mathbf{x}) = \bar{y} + \sum_{d=1}^D \text{split.contrib}(d, \mathbf{x}) = \bar{y} + \sum_{j=1}^p \text{feat.contrib}(j, \mathbf{x})$$

Because a feature can appear at more than one split (or not at all), you sum its contributions across every split it participates in to get one number per feature — conceptually parallel to how [[linear-regression]] decomposes a prediction into per-feature weighted effects, just derived from tree structure instead of coefficients.

### Worked example: bike rentals

Fitting a depth-2 regression tree on the bike-rental data selects the recent rental count (`cnt_2d_bfr`) and temperature (`temp`) as split features: broadly, more recent rentals predicts more future rentals, and — if recent rentals were low — temperature then decides whether the prediction leans up or down. A depth-limited tree diagram shows *which* features were used but not their relative importance; letting the tree grow deeper and computing Gini-based importance instead ranks `cnt_2d_bfr` highest, followed by temperature and season, with weather least important. (Per the caveat above, this Gini ranking may itself be somewhat inflated for the numeric features relative to weather's several categories — reason enough to cross-check with [[permutation-feature-importance]].)

## Strengths

- Trees naturally **capture interactions**: a split's meaning is conditional on every split above it in the path, so the model doesn't need explicit interaction terms the way linear models do.
- Data lands in **distinct, human-graspable groups**, often easier to reason about than points on a linear model's multi-dimensional hyperplane.
- A **natural node-and-edge visualization** comes for free.
- **No feature transformation needed**: CART (and most tree algorithms) is invariant to monotonic transformations and to feature scale — converting kilograms to grams changes the split threshold's numeric value but not the tree's structure or predictions, unlike linear models, which sometimes need an explicit log-transform.
- Per the book's own good-explanation criteria (see [[interpretability]]), trees genuinely satisfy several: they are **contrastive** ("if the feature had been on the other side of the split, the prediction would have been $y_2$ instead of $y_1$" — every other leaf is a ready-made "what-if" comparison), and if kept shallow (1-3 splits) they are **selective** — a depth-3 tree needs at most 3 features and split points to justify any single prediction. Truthfulness of the explanation tracks the tree's actual predictive performance, and because each split is a simple binary decision, the resulting explanations stay simple and general.

## Weaknesses

- **Poor at linear relationships**: a genuinely linear feature effect can only be approximated by a step function, which is an inefficient way to represent it.
- **Not smooth**: a tiny input change right at a split boundary can jump the prediction discontinuously. Molnar's house-price illustration: a tree splits on house size at 100.5 m²; a user measuring 99 m², then realizing they forgot a 2 m² storage room, tries both 100 m² and 101 m² and gets predictions of €200,000 and €205,000 — an unintuitively large jump for what should be a negligible size difference.
- **Unstable**: small training-data changes can flip which feature the first split uses, restructuring the entire tree beneath it (since every split's meaning depends on its parent). This structural fragility is part of why single trees get ensembled into random forests/boosted ensembles, trading away by-design interpretability for stability and performance — see [[surrogate-models]] for how one might approximate such a black-box ensemble back down to a single interpretable tree.
- **Interpretability collapses with depth**: the maximum number of terminal nodes is $2^{\text{depth}}$ for a binary tree (depth 1 → 2 leaves, depth 2 → 4, depth 3 → 8, ...), so a genuinely "readable" tree is necessarily shallow — at some cost to accuracy.

## When to reach for it

A good default when feature interactions matter but a fully transparent, visualizable model is still required; also a natural stepping stone before considering [[decision-rules]] (equally expressive but more compact — no replicated sub-trees) or moving to tree ensembles once by-design interpretability is an acceptable trade for performance.

## Related

- [[decision-rules]] — the IF-THEN generalization; IF-parts here are literally root-to-leaf tree paths
- [[rulefit]] — decomposes tree ensembles into rules, then fits a linear model over them
- [[permutation-feature-importance]] — corrects for Gini importance's bias toward high-cardinality features
- [[linear-regression]] / [[logistic-regression]] — the linear-model paradigm this method is the direct alternative to
- [[interpretability]] — source of the contrastive/selective explanation criteria trees satisfy well
- [[methods-overview]] — by-design branch of the taxonomy
