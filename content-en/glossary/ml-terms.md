---
title: Machine Learning Terms
category: glossary
chapter: A
status: fleshed-out
tags: [glossary, reference]
updated: 2026-12-02
---


# Machine Learning Terms

Source: Appendix A of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ), [original](https://christophm.github.io/interpretable-ml-book/what-is-machine-learning.html))

Appendix A's baseline vocabulary — the plain-ML terms Molnar uses precisely throughout the book. The appendix
exists "to avoid confusion due to ambiguity": words like *model*, *algorithm* and *learner* are used loosely in
everyday ML talk, and the book keeps them apart. Read alongside [[math-terms]] (the notation for the same
objects) and [[interpretability]] (the interpretability-specific vocabulary built on top).

## Algorithms, learners and models

**Algorithm**: A set of rules a machine follows to reach a goal — a recipe that fixes inputs, output and every
step in between. A cooking recipe is the book's example: ingredients in, dish out, instructions in the middle.

**Machine Learning**: Methods that let computers learn from data to make and improve predictions (cancer,
weekly sales, credit default). The appendix calls it a shift from "normal programming", where every instruction
is written out, to "indirect programming" through data.

**Learner** (Machine Learning Algorithm, "inducer"): The program that *learns* a model from data, e.g. a "tree
inducer" for decision trees.

**Machine Learning Model**: The *learned* program that maps inputs to predictions — the weights of a linear
model or neural network, the splits of a tree. Also called "predictor", "classifier" or "regression model". In
formulas it is $\hat{f}$ or $\hat{f}(x)$.

The one-line summary the appendix gives: a learner learns a model from labeled training data; the model makes
predictions. The distinction matters for interpretation — [[lofo-importance]], for instance, explains the
*learner* as much as the model, because it retrains.

## Data

**Dataset**: The table the machine learns from, containing features and target; used to induce a model, it is
the *training data*.

**Instance**: One row of the dataset — also (data) point, example, observation. It consists of feature values
$x^{(i)}$ and, if known, the target $y^{(i)}$.

**Features**: The inputs, one column each. The book assumes features are interpretable (temperature, height). It
calls this "a big assumption": if the inputs are hard to understand, the model is harder still. This is exactly
the gap the neural-network chapters address ([[learned-features]], [[detecting-concepts]]).

**Target**: What the machine learns to predict, $y$ or $y^{(i)}$.

**Machine Learning Task**: Dataset plus target; by target type it is classification, regression, survival
analysis, clustering or outlier detection.

**Prediction**: The model's "guess" for the target, $\hat{f}(x^{(i)})$ or $\hat{y}$.

## Interpretability vocabulary

**Black Box Model / White Box**: Models that do or don't reveal their mechanism through their parameters; the
white box is the book's *interpretable model*. Model-agnostic methods treat every model as a black box — see
[[black-box]].

**Interpretable Machine Learning**: Methods and models that make the behavior and predictions of ML systems
understandable to humans — the book's subject, unpacked in [[interpretability]] and [[methods-overview]].

## Related
- [[math-terms]]
- [[interpretability]]
- [[black-box]]
- [[fidelity]]
- [[data-and-models]] — the datasets and models the book's examples use
- [[methods-overview]]
