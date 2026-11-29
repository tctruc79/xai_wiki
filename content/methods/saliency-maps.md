---
title: Saliency Maps
category: methods
subcategory: neural-network
chapter: 28
status: fleshed-out
tags: [pixel-attribution, gradient-based, saliency, sanity-checks, fidelity, integrated-gradients]
updated: 2026-07-23
---


# Saliency Maps

Source: Ch. 28 of the book ([raw](https://christophm.github.io/interpretable-ml-book/pixel-attribution.html), [original](https://christophm.github.io/interpretable-ml-book/pixel-attribution.html))

## Core idea

Saliency maps — also called sensitivity maps, pixel attribution maps, or gradient-based attribution methods —
are [[shapley-values]]/[[shap]]/[[lime]]-style feature attribution specialized to images: assign each pixel a
relevance score $R_i^c$ for how much it contributed to a classification score $S_c(\mathbf{x})$. They sit one
rung up from [[learned-features]] in this book's abstraction ladder — instead of asking what a *unit* generally
detects across many images, they ask which *pixels of this one image* drove *this one prediction*.

## Two orthogonal axes of method design

The confusing zoo of saliency methods sorts along two largely independent axes.

**How relevance is computed.** *Occlusion- or perturbation-based* methods (e.g. [[shap]], [[lime]] applied to
images) are model-agnostic: they manipulate parts of the image and observe the prediction change, never looking
inside the network. *Gradient-based* methods instead backpropagate $\partial S_c / \partial \mathbf{x}$ — the
sensitivity of the class score to each pixel — and differ mostly in *how* that gradient is computed and
propagated through non-linearities.

**What relevance is measured relative to.** *Gradient-only* methods (Vanilla Gradient, Grad-CAM) tell you only
the local slope: increasing this pixel's value would move the prediction up (positive gradient) or down
(negative), with magnitude giving the strength — but they say nothing about the *total* contribution relative to
any reference point. *Path-/baseline-attribution* methods compare the actual image to a reference image (often
an artificial "zero," e.g. flat gray) or a distribution of references, and divide the gap between actual and
baseline prediction among the pixels. Integrated Gradients and Deep Taylor Decomposition are gradient-based
members of this family; LIME and SHAP are model-agnostic members. Some baseline methods are "complete" — pixel
relevances sum exactly to the prediction-minus-baseline gap, mirroring Shapley's Efficiency axiom (see
[[shapley-axioms]]); SHAP and Integrated Gradients both have this property. The choice of baseline is not
innocuous: a different reference image changes the resulting attribution, so it should be a deliberately
"neutral" choice for the application, not an arbitrary convenience.

## The methods, one by one

**Vanilla Gradient** (Simonyan, Vedaldi & Zisserman 2014, originally "Image-Specific Class Saliency") is the
prototype the rest of the chapter builds on. Recipe: forward-pass the image; compute
$E_{grad}(\mathbf{x}_0) = \partial S_c/\partial \mathbf{x}|_{\mathbf{x}=\mathbf{x}_0}$ with all other classes'
logits zeroed out; visualize the resulting map (absolute value, or positive/negative separately). This amounts
to a first-order Taylor approximation of the highly non-linear score function, $S_c(\mathbf{x}) \approx
\mathbf{w}^T\mathbf{x}+b$, around the input. The catch is how to backpropagate through ReLU, which destroys the
sign of anything already zeroed: Vanilla Gradient passes the upper layer's gradient straight through wherever
the *lower* layer's activation was positive, and zeroes it out otherwise — $\partial f/\partial \mathbf{x}_l =
\partial f/\partial \mathbf{x}_{l+1} \cdot I(\mathbf{x}_l > 0)$. This produces a **saturation problem**: once a
ReLU'd unit's pre-activation sum has been pushed past its cap, both the activation and its local gradient are
flat, so Vanilla Gradient reports zero importance for inputs that are, in fact, driving that saturated behavior.

**DeconvNet** (Zeiler & Fergus 2014) is nearly identical mechanically — the only difference is which layer's
sign pattern gates the backward ReLU pass. Where Vanilla Gradient tests the *lower* layer's forward activation
($\partial f/\partial \mathbf{x}_l = \partial f/\partial \mathbf{x}_{l+1}\cdot I(\mathbf{x}_l>0)$), DeconvNet
tests the *upper* layer's backward-flowing reconstruction instead ($R_n = R_{n+1}\cdot I(R_{n+1}>0)$) — it
"remembers" which upper-layer activations were zeroed in the forward pass and re-zeroes those same positions
going down, regardless of the lower layer's own sign. Despite looking like a completely different framework in
the original paper (built around reversing convolution, pooling, and activation operators), it collapses to
this one-line variant of Vanilla Gradient.

**Grad-CAM** (Selvaraju et al. 2017, Gradient-weighted Class Activation Mapping) backpropagates only as far as
the *last convolutional layer* rather than all the way to the input pixels, trading fine detail for a
coarse-but-class-discriminative localization. The recipe: forward-pass; take the pre-softmax score for class
$c$; zero other classes; backpropagate $\partial y^c/\partial A^k$ to the $k$ feature maps of the last conv
layer; global-average-pool each feature map's gradient into a single importance weight
$\alpha_k^c = \frac{1}{Z}\sum_{u,v}\partial y^c/\partial A^k_{uv}$; form the weighted sum of feature maps
$\sum_k \alpha_k^c A^k$; pass it through ReLU (keeping only pixels that *positively* support class $c$, since
feature maps otherwise encode information relevant to every class at once); rescale to $[0,1]$ and upsample onto
the original image for overlay. Because it operates at the resolution of the last conv layer's feature maps
(coarser than the input due to pooling), the resulting heatmap is blocky. **Guided Grad-CAM** compensates: run
both Grad-CAM and a pixel-resolution method like Vanilla Gradient or Guided Backpropagation on the same image,
upsample Grad-CAM's map with bilinear interpolation, and multiply the two element-wise — Grad-CAM acts as a lens
that focuses a fine-grained but class-agnostic-looking attribution map onto the class-relevant region.

**SmoothGrad** (Smilkov et al. 2017) is not a standalone method but a variance-reduction wrapper applicable to
*any* gradient-based method: generate $N$ noisy copies of the image by adding Gaussian noise
$\mathbf{g}_i \sim N(0,\sigma^2)$, compute an attribution map for each, and average:
$R_{sg}(\mathbf{x}) = \frac{1}{N}\sum_i R(\mathbf{x}+\mathbf{g}_i)$. The rationale is that gradients of a
network trained purely for classification accuracy fluctuate sharply at small input scales (there's no training
incentive for smoothness), and averaging over small perturbations cancels that noise out. The authors' suggested
settings: noise level $\sigma/(x_{max}-x_{min})$ between 0.1 and 0.2, and $N=50$ samples (diminishing returns
beyond that).

**Worked comparison from the book.** On VGG-16, three images are classified: a dog (correctly, "Greyhound,"
35%), a bowl of ramen (correctly, "Soup Bowl," 50%), and an octopus (incorrectly, "Eel," 70%). Vanilla Gradient
and SmoothGrad both highlight the dog reasonably, but also light up parts of a book behind it for no clear
reason; Grad-CAM, oddly, highlights *only* the book, not the dog at all. On the soup image, Vanilla Gradient
produces near-uninterpretable noise ("afterimages from staring at the sun"); SmoothGrad highlights specific
ingredients (egg, meat) and the chopstick area; Grad-CAM highlights the egg and, inexplicably, the upper rim of
the bowl. The octopus/eel explanations are messier still across all three methods. The book's own conclusion:
you cannot tell from these maps alone whether the network actually used the bowl's shape, the ingredients, or
something else entirely — the maps are each internally plausible but mutually inconsistent, and there is no
ground truth to adjudicate between them.

## Sanity-check and fragility failures — the chapter's central caution

This chapter is the book's clearest cautionary tale for [[fidelity]]: a saliency map looking visually plausible
is not evidence that it reflects the network's actual computation. Three documented failure modes, each from a
different angle:

- **Fragility (Ghorbani, Abid & Zou 2019).** Small, *adversarial* perturbations to an image — imperceptible to
  a human and leaving the model's prediction completely unchanged — can be crafted specifically to relocate
  which pixels a saliency method highlights, entirely independent of what the model is actually doing. This is,
  in effect, an adversarial attack aimed at the explanation instead of the prediction.
- **Input-shift invariance failure (Kindermans et al. 2019).** Add a constant shift to every pixel of every
  image, and correspondingly adjust the first layer's bias so that the shifted network produces *exactly* the
  same predictions and *exactly* the same gradients as the original, unshifted network. Despite the underlying
  computation being provably identical, several popular attribution methods — DeepLift, Vanilla Gradient,
  Integrated Gradients — produce *different* saliency maps for the shifted vs. unshifted network. Since nothing
  about the model's actual function changed, this is a direct fidelity violation: the explanation is tracking an
  arbitrary preprocessing choice, not the model.
- **Sanity checks (Adebayo et al. 2018).** A real explanation should change substantially when you randomize
  the model's weights (layer by layer) or the training labels — if it doesn't, the method isn't actually
  reading anything specific to what the model learned, and is behaving like an edge detector: something that
  requires no training at all and just responds to raw pixel contrast. Testing Vanilla Gradient, Gradient ×
  Input, Integrated Gradients, Guided Backpropagation, Guided Grad-CAM, and SmoothGrad-on-Vanilla-Gradient: only
  **Vanilla Gradient and Grad-CAM passed** this insensitivity check; **Guided Backpropagation and Guided
  Grad-CAM failed** — their output maps look nearly identical whether or not the model or labels are randomized.
  This is a genuinely uncomfortable result, since Guided (Grad-)CAM is one of the more commonly used, visually
  "cleaner" methods in practice. A follow-up, **Tomsett et al. (2020), "Sanity Checks for Saliency Metrics,"**
  showed that even the *evaluation metrics* used to judge saliency methods are inconsistent with each other —
  so the meta-problem of "how do we know if a saliency method is any good" remains open on top of the
  object-level problem of "is this particular map any good."

## Strengths

- Visual and fast to interpret — humans read images far more quickly than tables of numbers.
- Gradient-based variants are far cheaper to compute than perturbation-based [[lime]]/[[shap]] applied to
  images, since they need only one (or a handful of noisy) forward/backward passes rather than many perturbed
  samples.
- A large, actively maintained toolkit exists to choose from (iNNvestigate, tf-keras-vis, DeepExplain), covering
  most of the methods above plus variants like PatternNet and Layer-wise Relevance Propagation.

## Limitations

- **No ground truth for "correct" attribution** exists — evaluation is largely qualitative ("these explanations
  look about right, let's publish"), and the worked comparison above shows how uncomfortable that is in
  practice.
- The fragility, input-shift, and sanity-check failures above jointly mean a saliency map's visual plausibility
  is not evidence it reflects real model behavior — corroborate with a second method, or an explicit sanity
  check, before trusting any single map.
- The state of evaluation is, in the book's own words, unsatisfactory: even the meta-level tools for judging
  saliency methods (sanity-check metrics) disagree with each other (Tomsett et al.), leaving practitioners
  without a settled way to tell a trustworthy map from an edge detector wearing a costume.
- Distinguishing "the network genuinely looked here" from "an edge/contrast detector would have lit up here
  regardless of training" remains, per the sanity-check literature, only partly solved even for the methods that
  pass current tests.

## Related

- [[learned-features]] — one rung down: what a unit generally detects vs. what mattered for one image and one
  prediction
- [[detecting-concepts]] — one rung up: pixel-level relevance vs. a human-nameable concept's global influence
- [[shapley-values]], [[shap]], [[lime]] — the general (non-image-specific) feature-attribution methods that
  occlusion-based saliency maps borrow directly, and whose completeness/Efficiency property some gradient-based
  methods (Integrated Gradients) also satisfy
- [[shapley-axioms]] — the completeness property some path-attribution saliency methods share with Shapley's
  Efficiency axiom
- [[fidelity]] — the fragility, input-shift, and sanity-check failures documented here are concrete, empirically
  demonstrated fidelity violations, not just theoretical worries
- [[adversarial-examples]] — the Ghorbani et al. fragility finding is itself essentially an adversarial attack,
  aimed at the *explanation* rather than the prediction, using the same small-perturbation machinery
- [[interpretability]] — safety/debugging use cases proposed for saliency maps inherit every caveat above; a
  map that passes sanity checks is a meaningfully stronger basis for trust than one that merely "looks right"
