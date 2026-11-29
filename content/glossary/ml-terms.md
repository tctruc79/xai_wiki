---
title: Machine Learning Terms
category: glossary
chapter: A
status: seed
tags: [glossary, reference]
updated: 2026-07-23
---


# Machine Learning Terms

Appendix A's baseline vocabulary — the plain-ML terms Molnar uses precisely throughout the book. Read
alongside [[interpretability]] and [[fidelity]], which build the interpretability-specific vocabulary on
top of this foundation.

## Core ML vocabulary

**Algorithm**: A defined set of rules/steps that gets you from inputs to an output — a recipe, not
specific to computers.

**Machine Learning**: The class of methods where a program improves its predictions by learning patterns
from data, rather than being explicitly hand-coded for every rule ("indirect programming").

**Learner** (aka Machine Learning Algorithm, "inducer"): The training procedure itself — the thing that
consumes data and produces a model (e.g., the tree-growing algorithm that produces a decision tree).

**Machine Learning Model**: The learned artifact that maps inputs to predictions — weights, splits,
parameters, whatever form the learner produced. Denoted f̂ (or f̂(x)). Also called a "predictor",
"classifier", or "regression model" depending on the task.

**Prediction**: The model's output for a given input — denoted f̂(x⁽ⁱ⁾) or ŷ.

## Data vocabulary

**Dataset**: A table of instances used to train (or evaluate) a model; contains both features and target.

**Instance**: One row of the dataset — a single data point/example/observation, made of a feature vector
x⁽ⁱ⁾ and (if labeled) a target y⁽ⁱ⁾.

**Features**: The input columns used to predict the target. The book assumes features are individually
human-interpretable (e.g., "temperature", "age") — a load-bearing assumption, since an uninterpretable
input makes any explanation of the model moot.

**Target**: The quantity being predicted, y (or y⁽ⁱ⁾ for one instance).

**Machine Learning Task**: A dataset paired with a target type — classification, regression, survival
analysis, clustering, or outlier detection, depending on what kind of target you're predicting.

## Interpretability vocabulary

**Black Box Model**: A model whose internal mechanism can't be understood just by inspecting its parameters.
Load-bearing enough across this wiki to get its own page — see [[black-box]].

**White Box**: The opposite of black box — what this book calls an "interpretable model," where the
internals are directly readable by a human (see [[interpretability]]).

**Interpretable Machine Learning**: The umbrella term for methods and models that make ML behavior and
predictions understandable to humans — the book's own subject, elaborated in [[interpretability]].

## Related
- [[interpretability]]
- [[fidelity]]
- [[black-box]]
- [[math-terms]]
