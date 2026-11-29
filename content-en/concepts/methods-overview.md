---
title: Methods Overview
category: concepts
chapter: 4
status: fleshed-out
tags: [taxonomy, model-agnostic, model-specific, SIPA, rashomon-effect]
updated: 2026-07-23
---


# Methods Overview

Source: Ch. 4 of the book ([raw](https://christophm.github.io/interpretable-ml-book/overview.html), [original](https://christophm.github.io/interpretable-ml-book/overview.html))

This chapter is the map referenced in [[introduction]] — the taxonomy every method chapter in the book (and
every `wiki/methods/` page) slots into. The top-level split:

```
Interpretability
├── By design (intrinsic/inherent) — e.g. linear/logistic regression, GAMs, decision
│                                     trees/rules, RuleFit
└── Post-hoc (applied after training)
    ├── Model-specific — only works for one model family (this book: neural networks)
    └── Model-agnostic — works on any model, further split by scope:
        ├── Local — explains one prediction
        └── Global — describes average/dataset-level behavior
```

## By design vs. post-hoc

**By design** (also "intrinsic" or "inherent") means the constraint is placed on the *training algorithm
itself*: ordinary least squares only ever searches over models that are linear in the inputs, so it's
guaranteed to produce something a human can read off directly, rather than an algorithm that happens to
produce an interpretable model as a side effect. This book's basic examples are linear regression, logistic
regression, GLM/GAM extensions, [[decision-tree]], [[decision-rules]], and [[rulefit]] — but Molnar notes many
more exist, from prototype-based vision transformers like ProtoViT (Ma et al. 2024, where an image
classification is a weighted sum of learned prototypes and sub-prototypes) to inherently interpretable boosted
tree ensembles (Yang et al. 2024 — ordinary gradient-boosted trees but with shallow max depth and effects
sorted explicitly into main effects vs. interactions, blurring by-design and post-hoc) to model-based boosting
(Bühlmann and Hothorn 2007, an additive combination of linear effects, splines, and tree stumps) and GAMs with
automatic interaction detection (Caruana et al. 2015).

Molnar is deliberately strict about the phrase "entirely interpretable," reserving it for only the very
sparsest or shallowest models (a short decision tree, a linear model with few coefficients) — and introduces a
**scope-of-interpretability ladder** worth applying to any new method you encounter: is the *entire model*
interpretable at once, are only *parts* of it interpretable (e.g., you can still read individual coefficients
out of a regression model with hundreds of features, even though the model as a whole isn't a single graspable
object), or are only individual *predictions* interpretable (his example: a hypothetical image-based k-nearest-
neighbor classifier, where a prediction is fully explained just by showing the k most similar training images,
even though nothing about "the model" as a whole is interpretable in any global sense — a decision tree's
individual prediction path is a milder version of the same idea)? The recommended habit is to explicitly ask
which rung of this ladder a new method operates on, rather than calling it "interpretable" as an undifferentiated
label.

By-design models tend to be easiest to debug and improve, since you get direct insight into the mechanism, and
they tend to shine at justification too — they more faithfully reflect how a prediction was actually produced,
and it's easier to check them against domain expertise (logistic regression is already the establishment
choice in medical research, for instance). Where they get genuinely mixed is "discover insights": they're
great for learning about the *model* itself, but using the model as a stand-in for learning about the *data* or
the world requires a nontrivial extra assumption — that the model's structure actually reflects reality — which
statisticians work hard to justify and need many assumptions to support. That assumption gets much harder to
defend the moment a better-performing but structurally different model exists, since you'd then need to argue
why your worse-performing, simpler model is the one that's telling the truth. Compounding this: there are often
multiple models with near-identical predictive performance but different internal stories, a phenomenon Molnar
calls the **[[rashomon-effect|Rashomon effect]]**, after the 1950 Kurosawa film in which four witnesses give
four mutually incompatible but individually plausible accounts of the same murder. The practical problem with
this model multiplicity isn't philosophical — it's that it's genuinely unclear *which* equally-good model you
should even be interpreting.

## Model-agnostic methods and the SIPA principle

Post-hoc methods split into **model-specific** (only works for one model family — this book's neural-network
chapters: [[learned-features]], [[saliency-maps]], [[detecting-concepts]], [[adversarial-examples]],
[[influential-instances]]) and **model-agnostic** (treats the model purely as a [[black-box]], driven only by
its inputs and outputs, ignoring internals entirely).

Model-agnostic methods share a common mechanical pattern Molnar calls the **SIPA** loop (Scholbeck et al.
2020): **S**ample data, perform an **I**ntervention on it (e.g., permute one feature's values), get the
model's **P**redictions on the manipulated data, and **A**ggregate the results into a summary. Permutation
feature importance is the cleanest illustration: sample the data, intervene by shuffling one feature's column,
get predictions on the shuffled data, then aggregate by comparing the resulting loss against the original loss.
Because SIPA only ever touches inputs and outputs, it never needs to read out coefficients or weights — that's
precisely what makes the whole family model-agnostic.

This separation between modeling and interpretation adds a genuinely new conceptual layer to the ML pipeline:
the real world gets captured as data, a model is learned from that data, and *on top of* that model sits an
interpretability layer that humans actually consume — three distinct stages instead of two. For by-design
models, the model layer and the interpretability layer collapse into one; for model-agnostic post-hoc methods,
they stay genuinely separate. That separation (per Ribeiro, Singh, and Guestrin 2016) buys real flexibility:
you can swap the underlying model — say from XGBoost to something else entirely — and keep using the same
[[partial-dependence-plot|PDP]], or keep the model fixed and swap PDP for [[accumulated-local-effects|ALE]]
without retraining anything. Some model-agnostic methods even let you swap the *feature representation* used
for the explanation itself — e.g., explaining an image classifier's output in terms of superpixel patches
rather than raw pixels. The cost of this flexibility shows up specifically when you're using a by-design
model directly: if you're reading coefficients off a linear regression model and then switch to a rule-based
classifier, the *means* of interpretation changes along with the model, because by-design interpretation and
model-agnostic interpretation aren't freely interchangeable in that direction.

Model-agnostic methods split further into **local** (explain one prediction) and **global** (describe
average, dataset-level behavior).

**Local model-agnostic methods**: [[ceteris-paribus]], [[individual-conditional-expectation|ICE]], [[lime]]
(local surrogate modeling), [[anchors]] (scoped rules — conditions that "anchor" a prediction so that it stays
fixed no matter how other features change), [[counterfactual-explanations]] (which features would need to
change, and by how much, to get a different outcome), [[shapley-values]], and [[shap]] (a computation method
for Shapley values that also enables several global interpretations built from combinations of local Shapley
values across a dataset). LIME and Shapley values/SHAP are *attribution* methods — they explain one prediction
as a sum of per-feature contributions. Ceteris paribus and ICE are *sensitivity* methods instead — they hold
everything but one feature fixed and watch how the prediction responds. Anchors and counterfactuals sit
somewhere in between, relying on a subset of features rather than either a full additive decomposition or a
single-feature sweep. For debugging, local methods give a valuable "zoomed in" view — Molnar suggests looking
specifically at explanations for the *worst*-error prediction to judge whether it's a genuinely hard data
point, a model that isn't good enough, or a mislabeled instance — though it's the global methods that tend to
be more useful for actually improving a model once you've found a problem. For justification, the usefulness
is genuinely mixed: ceteris paribus and counterfactual explanations are strong because they faithfully reflect
the model's raw predictions with no extra approximation layer, whereas attribution methods like SHAP or LIME
are themselves a kind of secondary model (or at least a more complex estimate) layered on top of the model
being explained, which per Rudin's critique makes them a weaker fit for high-stakes justification (see
[[goals-of-interpretability]]). For insight, local attribution methods that work against a reference dataset
(Shapley values in particular) let you compare a prediction against different subsets of that reference data,
enabling a range of different questions — though the general usefulness of any model-agnostic method, local or
global, still depends on the underlying model actually being good.

**Global model-agnostic methods**, describing dataset-level average behavior, split into two families.
**Feature effects** — [[partial-dependence-plot|PDP]], [[accumulated-local-effects|ALE]],
[[feature-interaction|the H-statistic]], and [[functional-decomposition]] — show the relationship between
inputs and outputs. **Feature importance** — [[permutation-feature-importance|PFI]], [[lofo-importance|LOFO]],
and SHAP-based importance — instead rank features, with "importance" defined a bit differently by each method.
[[surrogate-models|Global surrogate models]] (replace the whole model with a simpler stand-in for
interpretation) and [[prototypes-and-criticisms]] (representative and atypical data points used to make a
distribution more interpretable) round out the set. Because global methods are usually expressed as expected
values over the data distribution — a PDP, for instance, is the expected prediction when every other feature
is marginalized out — they're well suited to debugging (you're diagnosing systematic behavior, not one
instance) and especially LOFO, which is closely related to feature-selection methods and directly useful for
model improvement. For justification they offer broad strokes rather than instance-level accounting — "these
were the overall important features" — which pairs naturally with by-design models: a decision-rule list
already justifies individual predictions well, but a global method can additionally justify the *model as a
whole* by showing overall feature importance. Any global method can also be applied to a subset of the data
rather than the whole dataset, turning it into a "group-wise" or "regional" variant — useful whenever a
single dataset-wide number would obscure subgroup differences (see [[data-and-models]]'s discussion of
Simpson's paradox for exactly this risk).

### Model-specific post-hoc methods

Model-specific methods only work for one particular model family, and this book restricts its coverage of them
to neural networks. The motivating problem is scale: making a single prediction with a neural network can
involve millions of weighted multiplications and nonlinear transformations across many layers, far beyond what
a human could trace by hand — so neural networks need dedicated interpretation methods rather than relying on
model-agnostic tools alone. They're also an unusually rewarding target for model-specific interpretation
precisely because they learn internal features and concepts in their hidden layers, and because their
gradients can be exploited for computationally efficient interpretation methods that a black-box treatment
couldn't access. The book covers five specific questions this way: [[learned-features|what features did the
network learn]] (feature visualization), [[saliency-maps|how did each pixel contribute to a prediction]],
[[detecting-concepts|which human-interpretable concepts did the network learn]], [[adversarial-examples|how
can the network be fooled]], and [[influential-instances|how influential was a given training point for a
given prediction]]. Model-specific methods are the strongest of the three families for learning about the
model itself, which indirectly helps both improvement and justification, but they share the same limitation as
by-design models when it comes to data insight: any claim about the *data* rather than the model still needs
a theoretical argument for why the model's internal structure reflects reality.

## The lines are blurred

Molnar closes the chapter by undercutting his own taxonomy a little, on purpose: is logistic regression really
"intrinsically interpretable" if you have to post-process its coefficients into odds ratios to interpret them,
and compute marginal effects — arguably itself a post-hoc method, and one that's just as applicable to other
model types — to interpret it at the level of probabilities? Are boosted tree ensembles really uninterpretable
in principle, given that capping max tree depth at 1 turns them into boosted stumps that behave like a
generalized additive model? And in the other direction: computing a linear regression prediction's Shapley
values is literally just multiplying each feature value by its coefficient and subtracting the average effect
computed from the data — a purely by-design-model computation that nonetheless produces something normally
classified as model-agnostic. The moral, in Molnar's own words redirected: interpretability is a fuzzy concept
throughout, and the practical stance is to embrace that fuzziness rather than get attached to one category,
mixing and matching approaches as the problem demands.

## Related
- [[method-map]] — places every method chapter on this taxonomy, with lineage and a question→method table
- [[introduction]] — sets up why this taxonomy is the book's spine
- [[goals-of-interpretability]] — use the goal to pick a branch of this taxonomy
- [[interpretability]] — definitions this taxonomy operationalizes
- [[data-and-models]] — the two datasets/models every taxonomy branch gets demonstrated on
- [[evaluation]] — Ch. 32 revisits Rashomon/consistency when scoring explanation methods
- [[black-box]] — the object model-agnostic methods are defined against
- [[shapley-values]] — the closing example of how blurred by-design vs. model-agnostic really is
