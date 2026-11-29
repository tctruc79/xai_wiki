---
title: Adversarial Examples
category: methods
subcategory: neural-network
chapter: 30
status: fleshed-out
tags: [robustness, security, perturbation, counterfactual-adjacent, fgsm, adversarial-training]
updated: 2026-07-23
---


# Adversarial Examples

Source: Ch. 30 of the book ([raw](https://christophm.github.io/interpretable-ml-book/adversarial.html), [original](https://christophm.github.io/interpretable-ml-book/adversarial.html))

## Core idea

An adversarial example is an input with a small, *intentional* perturbation that flips a model's prediction.
Mechanically it is a close cousin of [[counterfactual-explanations]] — both search for a minimally-different
input that produces a different output — but the intent is opposite: a counterfactual explains the model to
help a human understand or contest a decision; an adversarial example *deceives* the model (or the human relying
on it). Molnar recommends reading counterfactuals first because the optimization objectives are nearly
identical in form.

This is not an academic curiosity. The chapter opens with three concrete threat scenarios: a self-driving car's
sign-recognition software reads a lightly-defaced stop sign, engineered to look almost normal to a human but
built to register as a parking-prohibition sign to the model, and the car fails to stop; a spam email is crafted
to resemble ordinary correspondence closely enough to slip past a spam filter while still carrying its intended
payload; a suitcase scanner's weapon detector is fooled by a knife shaped to register as an umbrella. This
chapter is the book's direct case study for the **reliability/robustness** item on [[interpretability]]'s list
of things a good explanation should let you check (Ch. 2) — "small input changes shouldn't cause large
prediction changes." Adversarial examples are the empirical, repeatable demonstration that this property fails
for deep networks even when test-set accuracy is 100%.

## Method landscape

Most attack methods share a common shape — minimize the distance between the adversarial example and the
original instance while pushing the prediction toward a desired (wrong) outcome — but differ sharply in what
access to the model they assume and how the search is actually carried out.

**L-BFGS attack (Szegedy et al. 2014, "Intriguing Properties of Neural Networks").** The first gradient-based
method, minimizing
$$\text{loss}(\hat f(\mathbf{x}+\mathbf{r}), l) + c\cdot\|\mathbf{r}\|$$
over the perturbation $\mathbf{r}$, where $l$ is the desired (wrong) label, the first term pulls the prediction
toward $l$, the second penalizes how far the perturbed image has moved from the original, and $c$ balances the
two, subject to pixel values staying in $[0,1]$. This is essentially the same loss shape used to construct
counterfactual explanations — solved here with box-constrained L-BFGS, a gradient-based optimizer. The paper's
demonstration ("Something Is Wrong With My Dog") perturbed correctly-classified AlexNet images with a
perturbation invisible to a human eye, producing images all misclassified as "Ostrich."

**Fast Gradient Sign Method / FGSM (Goodfellow, Shlens & Szegedy 2015, "Disturbed Panda").** Rather than solving
a full optimization problem, FGSM takes a single step: for every pixel, nudge its value by a fixed
$\epsilon$ in the direction that increases the model's loss —
$$\mathbf{x}' = \mathbf{x} + \epsilon\cdot\text{sign}(\nabla_{\mathbf{x}} J(\boldsymbol\theta,\mathbf{x},y))$$
— using only the *sign* of the gradient, not its magnitude, applied uniformly. This works because architectures
that behave close to linearly in the region around the input (LSTMs, maxout networks, ReLU networks, and linear
models like logistic regression) are vulnerable to exactly this kind of extrapolation: pushing pixel values
slightly out of the training distribution along the model's locally-linear direction is enough to flip a
decision. A striking, and initially counter-intuitive, empirical finding: adversarial examples crafted against
one architecture often **transfer** and fool a different architecture trained on the same task, which is what
makes black-box attacks (below) practical at all. Goodfellow et al. also proposed the natural defense —
**adversarial training**: fold discovered adversarial examples back into the training set and retrain.

**One-pixel attack (Su, Vargas & Sakurai 2019).** Where FGSM changes every pixel by a little, this method
restricts itself to changing exactly **one** pixel, but by an unrestricted amount — different notion of
"closeness" entirely. It needs no gradient at all: it uses **differential evolution**, a population-based
search loosely modeled on biological evolution. Each candidate solution is a 5-element vector (pixel $x$- and
$y$-coordinates plus R, G, B values); starting from, e.g., 400 candidates, each generation produces children via
$\mathbf{x}_{g+1}^{(i)} = \mathbf{x}_g^{(r1)} + F\cdot(\mathbf{x}_g^{(r2)} - \mathbf{x}_g^{(r3)})$ — combining
three randomly chosen parent candidates with scaling factor $F$ (0.5 in the paper) — and the search stops once
any candidate causes a misclassification or a generation cap is hit. Demonstrated fooling ImageNet classifiers
into confidently reporting the wrong class (e.g. "toaster," "bathtub") from a single altered pixel.

**Adversarial patch (Brown et al. 2018, "Everything Is a Toaster").** Drops the closeness constraint on the
*whole image* entirely: instead of a small perturbation everywhere, this method optimizes a small,
**unrestricted, printable patch** that can be pasted anywhere in a scene. The patch image is optimized jointly
over many background images, many positions, scales, and rotations, so it works robustly "in the wild" rather
than for one specific photo — a VGG16 classifier can be made to call a banana a toaster by sticking a printed
label next to it.

**Robust 3D / Expectation Over Transformation, EOT (Athalye et al. 2018, "Never Bring a 3D-Printed Turtle to a
Gunfight").** Extends the patch idea into physical, three-dimensional objects that must survive being viewed
from arbitrary angles, distances, and lighting — ordinary 2D perturbation methods break the moment the image is
rotated or the viewpoint shifts. EOT instead optimizes the *expected* success of the attack over a whole
distribution $T$ of transformations (rotation, zoom, viewing angle):
$$\arg\max_{\mathbf{x}'}\ \mathbb{E}_{t\sim T}[\log \mathbb{P}(y_t \mid t(\mathbf{x}'))]$$
subject to the expected distance across transformations staying under a threshold,
$\mathbb{E}_{t\sim T}[d(t(\mathbf{x}'),t(\mathbf{x}))]<\epsilon$. The demonstrated result — a 3D-printed turtle
that TensorFlow's standard InceptionV3 classifies as a rifle from nearly every viewing angle — shows that
adversarial examples are not confined to careful digital manipulation; they can be manufactured as physical
objects.

**Black-box attack (Papernot et al. 2017).** All the methods above assume at least gradient access to the
target model. This one assumes almost nothing: query access only, no parameters, no training data, working even
against non-differentiable models like decision trees. The recipe: (1) start with a handful of same-domain seed
images (e.g. digit images if attacking a digit classifier); (2) query the black-box target for predictions on
the current set; (3) train a **surrogate model** (e.g. a neural network) to imitate the target's decision
boundary — approximating it, not matching its accuracy; (4) synthesize a new, larger set of images using a
heuristic that perturbs existing images in directions that increase the surrogate's output variance; (5) repeat
querying/training/augmenting for a fixed number of rounds; (6) craft adversarial examples against the *surrogate*
using FGSM or similar; (7) transfer those adversarial examples to attack the real, original target. Tested
against several commercial cloud image-classification services (with unknown training algorithms and
inaccessible models), this achieved up to 84% misclassification rates on crafted adversarial inputs — and
critically, it works even when the target has no usable gradient whatsoever.

## The cybersecurity framing

Molnar reframes the whole topic through Biggio & Roli's (2018) ten-year review of adversarial machine learning
as a cybersecurity problem rather than a modeling quirk, built on three "golden rules": **know your adversary**
(different applications have different attackers with different goals — a spam filter's adversary wants money
from victims, not just to break the classifier, and the appropriate defense depends on which); **be proactive**
(actively probe your own model for weaknesses — attacking your own system, and using interpretability methods
more broadly to understand feature importance and prediction behavior before deployment, are both proactive
moves, contrasted with the reactive posture of waiting to be attacked before responding); and **protect
yourself**. Attacks are also categorized by how much the attacker knows: **white-box** (full access — model
type, parameters, training data), **gray-box** (architecture/feature representation known, but not parameters
or training data), and **black-box** (query access only). The chapter's key security lesson is that black-box
attacks still succeed — obscuring model internals is *not* a sufficient defense on its own.

Defenses discussed, with mixed track records: **adversarial training** (iteratively retrain on newly discovered
adversarial examples — proactive but never fully closes the loop, since new attacks keep being found);
**robust optimization / invariance regularization**, drawing on game-theoretic framings of the attacker-defender
interaction; **ensembling** multiple classifiers and voting, which has no guarantee of working since all
ensemble members can share the same underlying vulnerability; and **gradient masking** (e.g. swapping in a
nearest-neighbor classifier specifically to remove a usable gradient) — explicitly called out as an
**ineffective** defense, since attacks like the black-box method above don't need gradients from the target at
all.

## Strengths (as an interpretability tool)

- Proactively searching for adversarial examples is itself a **debugging/stress-testing technique**: it
  surfaces exactly the kind of non-causal, brittle decision-boundary behavior that other explanation methods
  (e.g. [[saliency-maps]], [[learned-features]]) might not catch, since accuracy alone gives no signal about it.
- Directly connects to [[learned-features]]'s feature-visualization machinery: both are activation-maximization
  optimization problems over the input image, differing only in what's being maximized (an adversarial,
  incorrect class's score vs. a unit's own activation) and where the search starts (the real image to be
  deceived vs. random noise).
- Forces an explicit accounting of "known unknowns vs. unknown unknowns": ordinary ML predicts unseen data from
  a known distribution; defending against adversarial examples means robustly handling an *unknown* distribution
  of adversarially-constructed inputs — a strictly harder and more security-flavored problem.

## Limitations

- An **ever-escalating attack/defense arms race with no finish line** — new attacks routinely evade the latest
  defenses, mirroring the perpetual cat-and-mouse dynamic of spam filtering.
- The literature studied here is overwhelmingly **image-classification-focused**; coverage for tabular and text
  models is comparatively thin.
- **No defense discussed is fully solved** — ensembling and gradient masking both have known, exploitable
  failure modes, and even adversarial training only hardens against the specific attacks used to generate its
  training examples, not attacks in general.

## Related

- [[counterfactual-explanations]] — nearly identical optimization objective (minimal perturbation, target
  outcome), opposite intent: help a human vs. deceive the model
- [[interpretability]] — this chapter operationalizes the "reliability/robustness" checkpoint from Ch. 2 with
  concrete, reproducible attacks
- [[learned-features]] — shared activation-maximization machinery; see "Connection to adversarial examples" in
  that chapter for the mirrored formulation
- [[influential-instances]] — the training-time analog: poisoning attacks reuse influence-function gradients to
  craft *training* data that degrades a future model, rather than perturbing a test-time input
- [[saliency-maps]] — saliency fragility (Ghorbani et al.) is essentially an adversarial attack aimed at the
  *explanation* rather than the prediction, using the same small-perturbation, prediction-preserving approach
