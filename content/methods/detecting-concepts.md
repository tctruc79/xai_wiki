---
title: Detecting Concepts
category: methods
subcategory: neural-network
chapter: 29
status: fleshed-out
tags: [tcav, concept-activation-vector, global-explanation, concept-based, concept-bottleneck-models]
updated: 2026-07-23
---


# Detecting Concepts

Source: Ch. 29 of the book ([raw](https://christophm.github.io/interpretable-ml-book/detecting-concepts.html), [original](https://christophm.github.io/interpretable-ml-book/detecting-concepts.html))

## Core idea

Feature attribution methods — [[saliency-maps]], [[shap]], [[lime]] — explain predictions in terms of the
model's own input features. For images that means individual pixels, and individual pixels are rarely
meaningful to a person on their own; more generally, a feature-attribution explanation can never mention a
concept that isn't literally one of the model's input dimensions. TCAV (Testing with Concept Activation Vectors;
Kim et al. 2018) is the top rung of this book's three-step abstraction ladder — [[learned-features]] asks what a
*unit* detects, [[saliency-maps]] asks which *pixels* mattered for one image — and TCAV asks whether the
network's behavior on a whole class statistically aligns with a **human-defined, arbitrary concept**: "striped,"
"red," "male," or anything else you can assemble example images for, even a concept the network was never
explicitly trained to output. This sidesteps both limitations at once: concepts are chosen by a person in
vocabulary a person understands, and they need not correspond to any single input feature or unit.

## Mechanics

**Step 1 — build a Concept Activation Vector (CAV).** Pick a bottleneck layer $l$. Assemble a *concept dataset*
representing concept $C$ (e.g. images of striped textures) and a *random dataset* of unrelated images. Run both
through the network up to layer $l$, collecting each image's activation vector. Train a binary linear classifier
(logistic regression or an SVM both work) to separate concept-dataset activations from random-dataset
activations. The classifier's coefficient vector, normalized to unit length, **is** the CAV
$\mathbf{v}_l^C$ — literally, the direction in layer $l$'s activation space that "points toward" concept $C$.

**Step 2 — conceptual sensitivity for a single input.** For an image $\mathbf{x}$, take the directional
derivative of the class-$k$ logit along the CAV:
$$S_{C,k,l}(\mathbf{x}) = \nabla h_{l,k}(\hat f_l(\mathbf{x})) \cdot \mathbf{v}_l^C$$
where $\hat f_l$ maps input to layer-$l$ activations and $h_{l,k}$ maps those activations onward to class $k$'s
logit. Since the gradient $\nabla h_{l,k}$ points in the direction that would most rapidly increase class $k$'s
score, and the dot product's sign depends only on the angle between that gradient and the CAV, $S_{C,k,l}>0$
means the CAV points within 90° of the "make this more like class $k$" direction — informally, "concept $C$
locally pushes this prediction toward class $k$."

**Step 3 — TCAV score, a global number.** Rather than reporting per-image sensitivities, aggregate over an
entire class: the TCAV score is the *fraction* of class-$k$ instances with positive conceptual sensitivity,
$$TCAV_{Q,C,k,l} = \frac{|\{\mathbf{x}\in \mathbf{X}_k : S_{C,k,l}(\mathbf{x})>0\}|}{|\mathbf{X}_k|}.$$
A score of 0.8 for concept "striped" and class "zebra" means 80% of zebra images have the striped concept
locally pushing the prediction toward "zebra" — a quantitative, statistical stand-in for "this classifier uses
stripes to recognize zebras," rather than an anecdotal impression from a handful of examples.

**Step 4 — significance testing.** A single CAV is trained against one arbitrary random dataset, so an unlucky
split could manufacture a spurious-looking concept out of noise. TCAV addresses this by repeating the whole
procedure: collect $N$ different random datasets (at least 10 recommended), train $N$ separate CAVs for the same
concept dataset against each, and compute $N$ TCAV scores. Then run a two-sided t-test comparing this
distribution of TCAV scores against the distribution obtained from **random CAVs** (CAVs trained using a random
dataset in place of the concept dataset) — a genuine concept should produce consistently high, low-variance
scores across random-dataset choices, while a spurious one should look statistically indistinguishable from
noise. When testing several concepts at once, apply a multiple-testing correction (Bonferroni in the original
paper) to the number of hypotheses (= number of concepts tested), or an unlucky one-in-twenty p-value will
eventually manufacture a "significant" concept out of nothing.

**Worked example.** For an InceptionV3 zebra classifier, using the "mixed4c" bottleneck layer, 50-image concept
and random datasets, and 10 random datasets for the significance test at $\alpha=0.05$: "striped" and
"zigzagged" both pass, with high TCAV scores, while "dotted" fails the significance test (p > 0.05) — a
quantitative confirmation of the intuitive claim that this classifier recognizes zebras by their stripes rather
than by dot patterns.

## Strengths

- **No ML expertise required from the concept author.** A domain expert only needs to assemble representative
  example images for a concept dataset — they never touch the model's architecture, weights, or training
  process — which makes TCAV usable by non-technical stakeholders in a way most other methods in this book
  aren't.
- **Customizable abstraction level and complexity.** Concepts can be as fine-grained or coarse as the available
  data supports; a domain expert who understands a problem deeply can curate a more complex concept dataset for
  a more fine-grained explanation, trading complexity for interpretability as needed.
- **Global rather than local.** One TCAV score characterizes a whole class's relationship to a concept, useful
  for finding systemic blind spots — e.g. discovering a zebra classifier is unexpectedly sensitive to "dotted"
  patterns because of an imbalanced training set — and, unlike a single-instance explanation, this is directly
  actionable: collect more of the underrepresented pattern, or fewer of the overrepresented one, and retrain.
- Because it works at the level of a whole class's behavior, TCAV can reveal that a model has learned to weight
  a concept "wrong" even when its overall accuracy looks fine — a failure mode purely local, prediction-level
  explanations are poorly positioned to surface.

## Limitations

- Needs **sufficiently deep layers**: concepts are less linearly separable in shallow-network activation spaces,
  so a linear CAV classifier fits poorly and TCAV's signal degrades in shallow networks.
- Requires a **labeled concept dataset per concept** — expensive whenever no off-the-shelf source of example
  images exists. ACE (Automated Concept-based Explanation) partially automates this by clustering segments of
  images from a class into candidate concepts rather than requiring hand-picked examples for every concept in
  advance.
- Struggles with very **abstract concepts** ("happiness") — since a concept is entirely defined by its dataset,
  more abstract or general concepts require correspondingly larger, more carefully curated datasets to pin down
  as a coherent direction, and there's no guarantee a linear direction captures them well at all.
- Image-focused in practice; applications to text and tabular data remain comparatively immature, even though
  the underlying directional-derivative math has no image-specific requirement.
- Two intrinsically-interpretable architecture families are mentioned alongside TCAV as alternatives that trade
  post-hoc flexibility for concepts baked into the model by construction:
  - **Concept Bottleneck Models (CBM)**, structured like an encoder-decoder: the first half maps inputs to an
    explicit intermediate layer of concepts, the second half predicts the outcome from those concepts alone.
    Each bottleneck neuron's activation directly represents a concept's estimated presence/strength, and users
    can manually edit bottleneck activations to generate concept-level counterfactual explanations of the
    model's output.
  - **Concept Whitening (CW)** replaces a normalization layer (e.g. batch norm) with a whitening-transform-based
    layer so that the network's latent axes align with chosen concepts by construction, rather than needing to
    be discovered post hoc — useful for converting an already-trained image classifier into a more interpretable
    one without sacrificing performance.

## Related

- [[saliency-maps]] — one rung down the ladder: pixel-level relevance for one image rather than a concept's
  statistical influence across a class
- [[learned-features]] — Network Dissection is TCAV's spiritual predecessor, aligning individual *units* with
  concepts (an IoU score per channel) rather than testing a concept's directional effect on a whole *class*'s
  predictions
- [[interpretability]] — concept-based explanations are arguably the most human-friendly of this book's
  neural-network methods, phrased entirely in vocabulary a person chose rather than in pixels or gradients
- [[shapley-values]], [[shap]] — contrast: those attribute importance to input *features*; TCAV attributes
  importance to a *learned direction in activation space* corresponding to an arbitrary human concept, which
  need not map onto any single input feature at all
