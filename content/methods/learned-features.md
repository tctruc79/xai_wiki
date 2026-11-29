---
title: Learned Features
category: methods
subcategory: neural-network
chapter: 27
status: fleshed-out
tags: [feature-visualization, activation-maximization, network-dissection, cnn, interpretability-illusion, disentanglement]
updated: 2026-07-23
---


# Learned Features

Source: Ch. 27 of the book ([raw](https://christophm.github.io/interpretable-ml-book/cnn-features.html), [original](https://christophm.github.io/interpretable-ml-book/cnn-features.html))

## Core idea

Convolutional networks are usually praised for removing the need for hand-engineered features — feed in raw
pixels and the network learns its own hierarchy of representations in its hidden layers. That is exactly what
makes them opaque: the "features" the SVM-plus-hand-crafted-edges era used to name explicitly are now buried
inside millions of weights. Two techniques try to make those internal features legible again. **Feature
Visualization** shows what a unit looks for by synthesizing an image that maximizes its activation.
**Network Dissection** goes further and measures, with an actual number, whether that unit's response lines up
with a concept a human would recognize. Together they are the first, most granular rung of a three-step ladder
this book climbs: [[learned-features]] (what does *this unit* detect, in general) → [[saliency-maps]] (which
*pixels of this one image* mattered for *this one prediction*) → [[detecting-concepts]] (does the whole network
statistically rely on a human-named concept, in general, across a class). This chapter is the only one of the
three that opens up the network's internals rather than only watching its input-output behavior.

## Feature visualization

The four convolutional stages of a typical image classifier learn features of increasing abstraction: the
earliest layers pick up edges and simple textures; middle layers combine these into more complex textures and
recognizable patterns; the last convolutional layers assemble parts and whole objects; and the fully-connected
layers at the very end just recombine those high-level activations into class scores. Feature visualization asks,
for one specific "unit," what input would make it fire hardest. A unit can be a single neuron, a whole channel
(feature map — summing activation over every spatial position), an entire layer (used e.g. by Google's DeepDream,
which repeatedly folds a layer's visualized features back into an image to produce dream-like distortions), or
even the pre-softmax logit for a class (recommended over the post-softmax probability, since the softmax can be
maximized just by suppressing other classes rather than genuinely exciting the target one).

**The optimization loop.** With the trained weights held fixed, feature visualization treats the *input image*
itself as the free variable:

$$\mathbf{x}^* = \arg\max_{\mathbf{x}} h_{n,u,v,z}(\mathbf{x})$$

for a single neuron at layer $n$, spatial position $(u,v)$, channel $z$; for the whole channel you instead
maximize $\sum_{u,v} h_{n,u,v,z}(\mathbf{x})$, weighting every spatial position in that channel equally. You can
also maximize *random directions* in activation space (linear combinations of neurons, including negative
weights) to see how neurons in a channel interact, or minimize instead of maximize — which is not just an
activation of zero but a genuinely different, sometimes unrelated, picture: one Inception V1 neuron is maximally
activated by wheels but its negative direction resembles something with eyes.

Two ways to find $\mathbf{x}^*$ are possible. The lazy option is to just search training images for whichever
ones happen to activate the unit most — cheap, but useless for isolating cause: if the top-activating images all
show a dog next to a tennis ball, you can't tell whether the unit is a "dog detector," a "tennis ball detector,"
or both. The real approach is to *generate* a new image from scratch via gradient ascent, usually starting from
random noise. Raw optimization from noise tends to produce adversarial-looking static rather than anything a
person would recognize, so practitioners add regularizers: jitter, rotation, and scaling of the image between
optimization steps; frequency penalties that discourage high-frequency noise between neighboring pixels; or a
learned image prior from a GAN or denoising autoencoder that constrains the search to "natural-looking" images.
With enough of this scaffolding, lower layers converge to edges and colors, higher layers to parts, faces, and
whole objects — visually confirming the hierarchy claimed above.

**Beyond images.** Nothing about the activation-maximization *math* is CNN-specific — you could optimize a
tabular input to maximize a fully-connected network's neuron, but the result (some combination of "number of
prior credits," "number of mobile contracts," etc.) is much harder to eyeball than an image. Recurrent networks
on text fare better: Karpathy et al. (2015) found individual neurons in a character-level language model that
track syntactic state directly — one lit up when an opening parenthesis appeared and switched off at its
matching close, others fired at line-ends or inside URLs — though these were discovered by *inspecting*
activations on real training text, not by optimization.

## Network Dissection

Feature visualization only produces a *picture*; it doesn't prove a unit represents a *concept*, and gives no
score for how well it does. Network Dissection (Bau et al. 2017) supplies both, built around one hypothesis
worth stating explicitly: that CNN units learn **disentangled** concepts — i.e., that individual channels (not
distributed combinations of channels) correspond one-to-one to nameable, real-world things. If this were fully
true for a network, interpretability would be transformative: you could identify the "husky" unit, check
whether it depends on "dog snout," "fluffy fur," and "snow" units from the previous layer, and immediately see
that a husky-on-snow photo will misfire as "wolf" — a fully causal, auditable failure mode, the same one
[[interpretability]]'s husky/wolf story turns on. You could similarly scan for a hidden "skin color" unit
feeding a salary predictor. Real CNNs are not fully disentangled — but Network Dissection quantifies exactly how
far short of that ideal they fall.

**The three-step algorithm.**

1. **Collect ground truth.** Bau et al. assembled the **Broden** dataset ("broadly and densely labeled") —
   60,000 images, pixel-level segmented (whole-image labels for a few source sets), covering 1,000+ concepts
   across six abstraction levels: 468 scenes, 585 objects, 234 parts, 32 materials, 47 textures, 11 colors.
2. **Retrieve activations, per channel, without touching concept labels yet.** For each channel $k$ and every
   Broden image $\mathbf{x}$, forward-propagate and record the channel's activation map $A_k(\mathbf{x})$. Pool
   this over the whole dataset to get the channel's activation distribution $\alpha_k$, and take its 0.995
   quantile $T_k$ as a threshold (only the top 0.5% of activations count). For each image, upscale the (usually
   lower-resolution) activation map to the image's resolution — call it $S_k(\mathbf{x})$ — and binarize it
   against $T_k$ to get a mask $M_k(\mathbf{x})$.
3. **Score alignment against concepts via Intersection-over-Union.** For channel $k$ and concept $c$ with ground
   truth mask $L_c(\mathbf{x})$:
   $$IoU_{k,c} = \frac{|M_k(\mathbf{x}) \cap L_c(\mathbf{x})|}{|M_k(\mathbf{x}) \cup L_c(\mathbf{x})|}$$
   Interpreted as the accuracy with which unit $k$ detects concept $c$. A channel is declared a "detector" for
   concept $c$ once $IoU_{k,c} > 0.04$ — a threshold the original authors chose empirically, not a principled
   cutoff.

## Worked findings

Applying this across AlexNet, VGG, GoogleNet, and ResNet, trained from scratch on ImageNet, Places205, and
Places365 (plus self-supervised pretext tasks like frame-order prediction and colorization), produced a rich set
of comparative results:

- Lower layers detect colors/textures, higher layers detect parts/objects — confirming the feature-visualization
  story with a number attached.
- **Batch normalization reduces** the count of unique concept detectors.
- **Many units duplicate the same concept** — VGG-on-ImageNet alone has 95 distinct "dog" channels (4 in
  conv4_3, 91 in conv5_3) at the $IoU \geq 0.04$ cutoff.
- More channels per layer, more training data, more training iterations, and greater depth all **increase** the
  number of unique detectors; self-supervised training produces **fewer** detectors than supervised training.
- Architecture ranking by unique-detector count: ResNet > VGG > GoogleNet > AlexNet. Dataset ranking:
  Places365 > Places205 > ImageNet.
- Different random seeds give slightly different detector counts — disentanglement is not a deterministic
  property of the architecture alone.
- In transfer learning, a unit's concept can **drift**: a channel that was a dog detector under object
  classification became a waterfall detector after fine-tuning for scene classification.
- **The rotation experiment — the chapter's central result.** Take the 256 channels of VGG's conv5 layer and
  compute 256 new channels as linear combinations (a rotation) of the originals. This *entangles* the channels
  while leaving the network's discriminative accuracy completely unchanged (it's an orthogonal transform of an
  otherwise-equivalent representation). The number of channels aligned with any concept collapses. Two
  conclusions follow directly: interpretability of a CNN is **basis-dependent**, not an intrinsic property of
  its function — random channel combinations are far less likely to align with a concept than the original,
  as-trained basis — and interpretability is **independent of discriminative power**: a network can be
  equally accurate and arbitrarily more or less "disentangled," because accuracy only constrains the function
  the network computes, not which coordinate system it's expressed in.

Network Dissection has also been applied to GANs, checking whether individual generator units correspond to
objects being drawn into a scene.

## Strengths

- Unique window into a black box's internal hierarchy (edges → textures → objects), and Network Dissection
  turns "this looks like a concept" into a comparable, falsifiable score (IoU) instead of pure eyeballing.
- Network Dissection **automatically** links units to concepts across an entire network — no manual per-unit
  judgment call needed once the labeled dataset exists.
- Feature visualization is an excellent non-technical communication tool for "what does a neural network learn."
- Network Dissection surfaces concepts **beyond the classification task's own output classes** — a network
  trained only to say "zebra" or "not zebra" can still be checked for a "stripes" or "skyscraper" detector
  buried inside it, provided the concept has an entry in the labeled dataset.
- Composable with [[saliency-maps]]-style attribution: pairing a unit's feature visualization with a saliency
  map for where in an image it fired gives a joint "what feature, and where" explanation (as in distill.pub's
  *Building Blocks of Interpretability*).

## Limitations

- **Scale.** Thousands to millions of units exist even in moderate networks (Inception V1 alone has 5,000+
  channels across nine convolutional layers); reviewing positive *and* negative-direction visualizations plus a
  few maximally/minimally activating training images per unit would mean displaying 50,000+ images.
- **Many visualizations are simply not interpretable** — some units respond to abstract patterns with no
  corresponding word or human concept ("maybe there needs to be some yellow in the image").
- **Illusion of interpretability.** Naming a handful of units by their apparent concept does not mean the
  network is understood: units interact nonlinearly, many co-detect the same concept, some detect nothing
  nameable at all, and positive/negative activations of the same unit are unrelated to each other. This is
  exactly the over-trusting-explanations trap [[interpretability]] warns about — even architectures like ResNet
  or Inception, which do have many concept-aligned units, still have plenty of unaligned ones and mediocre IoU
  scores on the aligned ones.
- Network Dissection needs **expensive pixel-level concept annotations** — Broden-scale, densely labeled
  datasets are rare and costly to build.
- Network Dissection **only scores positive activations**; negative-direction activations (which feature
  visualization shows can carry their own, unrelated concept) are not evaluated at all — a known, unaddressed
  gap.
- The fully-disentangled, unit-by-unit-auditable network described above as the payoff is still hypothetical:
  real CNNs are measurably closer to it than a random basis, but far from it in absolute terms, so this
  diagnostic power is only partially realized today.

## Related

- [[saliency-maps]] — next rung up the ladder: where in a specific image the network looked, rather than what
  a unit represents in general
- [[detecting-concepts]] — next rung again: whether the network's behavior on a whole class relies on a
  human-named concept, tested statistically; Network Dissection is TCAV's spiritual predecessor at the unit
  level rather than the whole-network level
- [[adversarial-examples]] — identical optimization machinery (maximize a unit or class score by perturbing the
  input), redirected from understanding toward deception, and starting from a real image rather than noise
- [[interpretability]] — the "illusion of understanding" caution and the disentangled-network audit story both
  map directly onto Ch. 2's debugging/trust discussion
