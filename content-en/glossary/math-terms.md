---
title: Math Terms
category: glossary
chapter: B
status: fleshed-out
tags: [glossary, reference, notation]
updated: 2026-12-02
---


# Math Terms

Source: Appendix B of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ), [original](https://christophm.github.io/interpretable-ml-book/math-terms.html))

Appendix B's notation key — the symbol conventions Molnar reuses across every chapter's formulas. Keep this
page open as a lookup rather than reading it front to back. The ML meaning of each object is in [[ml-terms]].

## Observed data (lower case, bold for vectors/matrices)

| Symbol | Meaning |
|---|---|
| $x^{(i)}$ | feature vector of the $i$-th instance (one row) |
| $x_j$ | values of feature $j$ across instances (one column) |
| $x^{(i)}_j$ | value of feature $j$ for instance $i$ (one cell) |
| $\mathbf{X}$ | feature matrix: rows are instances, columns are features |
| $y^{(i)}$ | target value of instance $i$ |
| $\mathbf{y}$ | vector of all target values |
| $n$ | number of instances (rows of $\mathbf{X}$) |
| $p$ | number of features (columns of $\mathbf{X}$) |

## Random variables (upper case)

| Symbol | Meaning |
|---|---|
| $X_j$ | random variable for feature $j$ |
| $X$ | set of all the random variables |
| $\mathbb{P}$ | probability measure |
| $\mathbb{P}(X_j = c)$ | probability that $X_j$ takes the value $c$ |

## Why the case distinction matters

The split between upper-case random variables and lower-case observed values is not cosmetic — several methods
are defined by *which distribution* they average over:

- [[partial-dependence-plot]]: $\hat{f}_S(x_S) = \mathbb{E}_{X_C}[\hat{f}(x_S, X_C)]$ averages over the
  **marginal** distribution of the other features $X_C$; it is estimated by plugging in the observed
  $x_C^{(i)}$.
- [[accumulated-local-effects]]: averages over the **conditional** distribution of $X_C$ given $X_S$, which
  is what makes it robust to correlated features.
- [[shapley-values]] / [[shap]]: the value of a coalition is an expectation over the absent features, e.g.
  $\mathbb{E}_{X_{-j}}[\hat{f}(x_j, X_{-j})]$.
- [[permutation-feature-importance]]: marginal vs. conditional PFI differ in whether $X_j$ is drawn from
  $\mathbb{P}(X_j)$ or $\mathbb{P}(X_j \mid X_{-j})$.

## Symbols the appendix doesn't list

A few recurring symbols are defined in the chapters rather than the appendix: $\hat{f}$ for the trained model
(Appendix A), $S$ and $C$ for "features of interest" and "complement" (Ch. 19–22), $\phi_j$ for a Shapley value
(Ch. 17), $\mathbf{z}'$ for a [[coalition]] vector (Ch. 18), $M$ for the number of features in the SHAP
chapter, $\beta_j$ for regression weights (Ch. 6–8).

## Related
- [[ml-terms]]
- [[interpretability]]
- [[partial-dependence-plot]]
- [[accumulated-local-effects]]
- [[shapley-values]]
- [[coalition]]
