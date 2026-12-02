---
title: LIME
category: methods
subcategory: local-agnostic
chapter: 14
status: fleshed-out
tags: [local-surrogate, feature-attribution, perturbation, fidelity]
updated: 2026-12-02
---


# LIME (Local Interpretable Model-agnostic Explanations)

Source: Ch. 14 of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch14), [original](https://christophm.github.io/interpretable-ml-book/lime.html))

## Core idea

LIME (Ribeiro, Singh & Guestrin 2016) explains one prediction by fitting a simple, interpretable **local
surrogate model** — a model trained not on the original data, but on perturbations of the instance being
explained, weighted by how close each perturbation is to that instance. The framing device: forget the training
data entirely and imagine you only have query access to the black box — you can feed it inputs and read off
predictions as often as you like. LIME's whole strategy is to poke the box with variations of one data point and
watch what happens locally. The surrogate only has to be locally faithful (good **local fidelity** near
$\mathbf{x}$, in the book's own term) — it's allowed to be arbitrarily wrong everywhere else in feature space.

## Mechanics

The objective formalizes the trade-off between local fidelity and simplicity:

$$
\text{explanation}(\mathbf{x}) = \arg\min_{g \in G} L(\hat{f},g,\pi_{\mathbf{x}}) + \Omega(g)
$$

- $g$ ranges over an interpretable model family $G$ — typically sparse [[linear-regression]] (fit via Lasso) or
  a short [[decision-tree]].
- $L$ is a loss (e.g. mean squared error) measuring how well $g$ approximates $\hat{f}$'s predictions on the
  perturbed samples.
- $\pi_{\mathbf{x}}$ is a proximity kernel weighting perturbed samples by closeness to $\mathbf{x}$ — samples
  near $\mathbf{x}$ count more toward the fit than distant ones.
- $\Omega(g)$ penalizes model complexity (e.g., the number of nonzero coefficients $K$).

In practice only the loss term is actually optimized — the complexity budget $K$ is fixed by the user in
advance rather than solved for. Concretely, the **recipe** is:

1. Select the instance of interest.
2. Perturb the dataset around it and get the black box's predictions for the perturbed points.
3. Weight the new samples by proximity to the instance of interest.
4. Train a weighted, interpretable model on the perturbed-and-weighted data.
5. Explain the prediction by reading off the local model's coefficients/rules.

To hit exactly $K$ nonzero features, a few strategies work: start Lasso at a high regularization $\lambda$
(which zeroes out every coefficient) and relax $\lambda$ step by step until exactly $K$ features have nonzero
weight; or use forward/backward stepwise selection (start from the full or empty model and greedily add/remove
the feature that most improves fit until $K$ remain).

### Perturbation strategy is domain-specific

- **Tabular data**: perturb each feature independently by sampling from a normal distribution parameterized by
  that feature's training-data mean and standard deviation. Crucially, samples are drawn around the *training
  set's center of mass*, not around the instance being explained — this raises the odds that at least some
  perturbed points get a different prediction than $\mathbf{x}$ (so LIME has something to learn from), but it's
  also flagged as one of LIME's known weak spots.
- **Text**: represent the document as binary present/absent features per word, and generate perturbed samples by
  randomly deleting words.
- **Images**: segment the image into superpixels (contiguous regions of similar color) and randomly gray out
  (or otherwise blank) whole superpixels rather than individual pixels — perturbing single pixels wouldn't move
  the prediction enough to learn anything.

### The kernel-width problem, spelled out

LIME needs a proximity kernel to define "near $\mathbf{x}$." The reference Python implementation uses an
**exponential smoothing kernel** on normalized data with width set to $0.75\sqrt{p}$ ($p$ = number of columns)
— an arbitrary default with no principled derivation ("where does the 0.75 even come from?"). Kernel width
controls the neighborhood size: narrow means only very close points influence the fit, wide means distant points
do too. The book's own one-feature illustration shows the same instance's explanation *flipping sign* depending
purely on kernel width — the "true" local effect at one point reads as positive, negative, or null depending on
an arbitrary hyperparameter with no data-driven way to pick it. This gets worse in high dimensions, and it's
unclear whether a distance metric should even treat different features' units as comparable in the first place.

## Worked examples from the book

- **Tabular — penguin classification**: a random forest predicting P(female) explained with $K=2$ features for
  two instances shows that longer bill length and higher body mass are both associated with *lower* P(female) —
  a short, legible, per-instance story.
- **Text — YouTube comment spam**: a deep decision tree classifies 1,956 YouTube comments as spam/not-spam.
  Perturbing one comment by deleting words (e.g. "Christmas Song visit my ;)" from a 7-word original) yields a
  small dataset of word-subsets, each weighted by $1 - (\text{words removed}/\text{total words})$ — e.g. removing
  1 of 7 words gives weight $1-1/7=0.86$. Fitting the weighted local model on these variations surfaces that the
  word "channel!" alone carries a large positive weight toward the spam class, while a legitimate comment gets
  zero nonzero weights (removing any word never flips its predicted class).
- **Image — Inception V3 on a bowl of bread**: the top prediction is "Bagel" (P=0.77), then "Strawberry"
  (P=0.04). LIME's superpixel explanation highlights in green the image regions that push toward each label and
  in red the regions that push away — plausible for "Bagel" even though the model is factually wrong (there's no
  hole in the bread).

## Strengths

- **Model- and representation-swappable**: the same surrogate style (e.g., a short decision tree) can explain
  an SVM today and an XGBoost model tomorrow without changing how the explanation is consumed by its audience.
- **Benefits from decades of interpretable-model literature** — training and interpreting Lasso/short trees is
  well understood, so LIME inherits that maturity rather than reinventing it.
- **Selective, contrastive-looking explanations** (few nonzero coefficients) line up with the "good
  explanation" checklist from [[interpretability]] (short, selective).
- **Works across tabular, text, and image data** — one of the few methods spanning all three.
- **Easy to use** in practice, with mature `lime` packages in both Python and R.
- **Can use features the model itself never trained on**, provided a mapping exists — e.g. explaining a
  regression model trained on PCA components in terms of the original, human-legible survey questions.

## Limitations

- **Neighborhood definition is unsolved** — the kernel-width problem above. Molnar calls this LIME's single
  biggest practical problem and recommends only using LIME "with great care," trying multiple kernel settings
  per application and sanity-checking by eye each time.
- **Sampling ignores feature correlation** (independent per-feature Gaussian sampling), producing perturbed
  points that can be unlikely or physically nonsensical combinations.
- **Complexity $K$ must be fixed in advance** — a minor complaint on its own, but it's really the user being
  forced to hand-pick the fidelity/sparsity trade-off rather than the method resolving it.
- **Instability**: Alvarez-Melis & Jaakkola (2018) show that two very close instances can get markedly
  different explanations in simulation; Molnar reports the same in practice — repeating the sampling step alone
  can change the output. Instability undermines trust in any single explanation.
- **No fairness/completeness guarantee** — unlike [[shapley-values]], LIME doesn't guarantee the prediction is
  fully and fairly distributed among features; there's no axiomatic theory for why the local-linear assumption
  should hold, only an empirically-tuned local-fidelity score.
- **Can be gamed**: Slack et al. (2020) show LIME explanations can be manipulated by an adversarial data
  scientist to hide a biased model — the same critique applies to [[shap]].
- Molnar's summary verdict: local surrogate models are promising but still "in the development phase," with
  real open problems before they can be safely relied on.

## LIME vs. Shapley values / SHAP, and vs. Anchors

LIME and [[shapley-values]]/[[shap]] are both **additive local feature-attribution** methods (a weighted sum of
per-feature contributions), but only Shapley values carry a game-theoretic guarantee
([[shapley-axioms|Efficiency, Symmetry, Dummy, Additivity]]) that the attributions fairly and completely sum to
the prediction gap — LIME's local-linear fit has no such guarantee, only an empirically-tuned
fidelity/[[sparsity]] trade-off. Concretely: swap LIME's proximity-kernel weighting for the specific **SHAP
kernel** inside LIME's own weighted-regression procedure, and it recovers Shapley values exactly — see [[shap]]
for that construction in full.

[[anchors]] comes from the same research group (Ribeiro, Singh & Guestrin) as a direct successor: instead of a
linear surrogate, it returns an IF-THEN rule with an explicit validity scope (coverage), trading LIME's
continuous per-feature weights for a discrete, scoped guarantee that is faithful by design rather than by hope.

LIME is a **local** surrogate; the book's [[surrogate-models]] chapter covers the **global** version of the same
idea (approximate the whole model, not one neighborhood).

## Related

- [[shapley-values]] / [[shap]] — the axiomatically-grounded alternative attribution method, contrasted above
- [[anchors]] — same authors, rule-based rather than linear-surrogate explanations
- [[surrogate-models]] — the global counterpart to this local surrogate technique
- [[counterfactual-explanations]] — praised in that chapter as *not* suffering from LIME's extrapolation-danger
  because it only reports real model predictions, not a fitted local approximation
- [[interpretability]], [[fidelity]] — the human-friendly-explanation and truthfulness criteria LIME explicitly
  trades off against each other
- [[sparsity]], [[shapley-axioms]] — the two concepts LIME's own trade-offs are contrasted against above
- [[decision-tree]], [[linear-regression]] — the two most common surrogate model families LIME fits
- [[saliency-maps]], [[influential-instances]] — other local/instance-level explanation families for the
  neural-network case (pixel attribution and training-data attribution, respectively) that get compared against
  LIME on their own pages
- [[lime-vs-shap]] — side-by-side comparison with SHAP: theory, weighting, stability, when to use which
- [[counterfactuals-vs-anchors]] — LIME next to the two non-weight local explanations
