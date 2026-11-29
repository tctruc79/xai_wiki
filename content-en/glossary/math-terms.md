---
title: Math Terms
category: glossary
chapter: B
status: seed
tags: [glossary, reference, notation]
updated: 2026-07-23
---


# Math Terms

Appendix B's notation key — the symbol conventions Molnar reuses across every chapter's formulas. Keep
this page open as a lookup rather than reading it front to back.

## Instances and features

**x⁽ⁱ⁾**: The feature vector for the i-th instance (one row of data).

**x_j**: The column vector of one feature j's values across all instances.

**x⁽ⁱ⁾_j**: A single cell — the value of feature j for instance i.

**X**: The full feature matrix (rows = instances, columns = features).

**n**: Number of instances (rows in X).

**p**: Number of features (columns in X).

## Targets

**y⁽ⁱ⁾**: The target/label value for instance i.

**y** (bold): The vector of all target values across the dataset.

## Random variables and probability

**X_j**: The random variable a given feature j is modeled as drawing from (as opposed to x_j, the observed
column of realized values — the book is careful to keep the random-variable and observed-data notations
visually distinct).

**X** (the set): Shorthand for "all the random variables," i.e., the random-variable counterpart of the
feature matrix.

**ℙ**: The probability measure/operator — "the probability of."

**ℙ(X_j = c)**: The probability that random variable X_j takes the specific value c.

## Related
- [[ml-terms]]
- [[interpretability]]
