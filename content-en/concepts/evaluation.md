---
title: Evaluation of Interpretability Methods
category: concepts
chapter: 32
status: fleshed-out
tags: [evaluation, fidelity, stability, ground-truth, translucency, portability]
updated: 2026-07-23
---


# Evaluation of Interpretability Methods

Source: Ch. 32 of the book ([raw](https://christophm.github.io/interpretable-ml-book/evaluation.html), [original](https://christophm.github.io/interpretable-ml-book/evaluation.html))

The book's most "meta" chapter, explicitly aimed at researchers and practitioners going a level deeper than
just using the methods: having covered roughly two dozen interpretability methods, how do you actually judge
whether one is *good*? Molnar's starting problem, drawn from his own PhD experience in model-agnostic
interpretability, is that interpretability has **no ground truth** in real-world data — unlike supervised
learning, where you can benchmark a classifier's predictions against known-correct labels, there is no
analogous known-correct explanation to check an interpretation method against. The only place anything
resembling ground truth exists is simulated data, where you fully control the data-generating process and
therefore know, by construction, what the "true" feature effects and importances actually are.

## Three levels of evaluation (Doshi-Velez & Kim)

Molnar structures evaluation into three levels, from most to least expensive/rigorous:

**Application-level evaluation (real task).** The explanation is embedded into an actual product and tested
by real end users doing their real job. Molnar's example: fracture-detection software that locates and marks
fractures on X-rays. At this level, practicing radiologists would test the system directly, and a sensible
baseline for comparison is how good a human radiologist's own explanation of the same case would be. This is
the gold standard for evaluation, but it demands a carefully designed experiment, domain expertise on the
evaluation team, and is expensive to run since it requires recruiting the actual professional user population.

**Human-level evaluation (simple task).** A cheaper simplification of the same idea: the experiment structure
is similar, but laypeople stand in for domain experts. This is far cheaper to run — especially when the domain
experts in question are highly paid specialists like radiologists — and it's much easier to recruit enough
testers. A typical experiment shows users several candidate explanations and asks them to pick the best one, or
to predict what the model will do next based on an explanation.

**Function-level evaluation (proxy task).** No humans are involved at all — a proxy metric stands in for
explanation quality. This only makes sense once the relevant model class has already been evaluated by someone
else at the human level. Molnar's example: if it's already established (via prior human studies) that end
users can follow decision trees reasonably well, then tree depth becomes a valid proxy for explainability —
shorter trees score better, on the logic that a shallower tree is easier to trace by hand. It's sensible to add
a floor constraint here too — predictive performance shouldn't be allowed to degrade too much relative to a
larger, more accurate tree, or you're optimizing a proxy at the expense of the thing it was supposed to be a
proxy for.

The book's own focus from this point on narrows specifically to function-level evaluation of explanations for
individual predictions — which properties of an explanation would you actually look at, absent any human
subjects, to judge its quality?

## Properties of explanations

Since there's no ground truth to check against, Molnar instead lays out general properties that can be
evaluated qualitatively (and sometimes quantitatively), drawing on Robnik-Šikonja and Bohanec (2018). He's
candid that it isn't always clear how to formalize measurement for every property listed — part of the
research challenge in this area is figuring out how to actually compute some of these numbers, not just naming
them. The properties split into two groups: properties of the **explanation method** as a general-purpose
tool, and properties of a **specific explanation** it produces for one instance.

**Properties of explanation methods:**

- **Expressive power** — the "language" or structural form the method's outputs take: IF-THEN rules, a
  decision tree, a weighted sum of feature contributions, a natural-language sentence, or something else
  entirely. Different expressive forms suit different audiences and different follow-up uses (a rule can be
  directly acted on; a weighted sum supports ranking features by contribution).
- **Translucency** — how much the method needs to look inside the model it's explaining. A method built
  directly on a linear regression model's own coefficients (model-specific) has high translucency; a method
  that only perturbs inputs and watches outputs has zero translucency. High translucency lets a method exploit
  more information about the model, but low translucency buys portability instead — there's a direct trade-off
  between the two, and which side you want depends on the situation.
- **Portability** — the range of model families a method can be applied to. Because it's inversely related to
  translucency, low-translucency methods have the highest portability: [[surrogate-models|global surrogate
  models]] are plausibly the most portable method in the book, since they only need input/output access.
  Methods tied to a specific architecture (e.g., something that only works for recurrent neural networks) sit
  at the opposite end.
- **Algorithmic complexity** — the computational cost of actually producing the explanation. This matters most
  when explanation generation itself becomes a bottleneck, e.g., needing to explain every prediction in a
  high-throughput production system rather than a handful of instances for a report.

**Properties of individual explanations:**

- **Accuracy** — how well the explanation predicts *unseen data*, not just the instance it was built for. This
  matters most when the explanation is meant to substitute for the underlying model in making predictions.
  Low accuracy can still be acceptable if the underlying black-box model's own accuracy is also low and the
  goal is purely descriptive (explaining what the model does, not predicting reality) — in that narrower case,
  only fidelity matters, not accuracy.
- **Fidelity** — how well the explanation approximates the *underlying model's* predictions, as opposed to
  reality. Molnar calls this one of the most important properties overall: an explanation with low fidelity is
  useless as an account of the model, no matter how plausible it looks. Accuracy and fidelity are closely
  related but distinct — if the model has high accuracy and the explanation has high fidelity to that model,
  the explanation inherits high accuracy too, but the reverse doesn't automatically hold. Some methods only
  offer **local** fidelity — approximating the model well for a subset of the data ([[lime]], fit around one
  neighborhood) or even just a single instance ([[shapley-values]], exact only for the specific instance being
  explained) — rather than fidelity to the model everywhere. See [[fidelity]] for the fuller treatment of this
  distinction.
- **Consistency** — how much an explanation differs across *different models* trained on the same task that
  produce similar predictions. Molnar's own example: train an SVM and a linear regression model on the same
  task, get similar predictions from both, then compute explanations for both with the same method — if the
  explanations come out very similar, the method is highly consistent for this case. He flags this property as
  genuinely tricky to want unconditionally: two models can rely on entirely different features and still reach
  similar predictions — the **[[rashomon-effect|Rashomon effect]]** — in which case forcing high consistency
  would actually be *wrong*, since the explanations legitimately should differ. High consistency is only
  desirable when the models really do rely on the same underlying relationships; when they don't, low
  consistency is the honest outcome.
- **Stability** — how similar explanations are for *similar instances*, under a single fixed model (as opposed
  to consistency, which compares across models). High stability means small feature perturbations that don't
  meaningfully change the prediction also don't meaningfully change the explanation. Low stability can come
  from a genuinely high-variance explanation method, or from non-deterministic components inside the method
  itself — Molnar names [[lime]]'s random data-sampling step as a concrete source of instability. Unlike
  consistency, high stability is essentially always desirable.
- **Comprehensibility** — how well humans actually understand the explanation. Molnar calls this "the elephant
  in the room": it looks like just one property on a long list, but it may be the single most important one in
  practice, and it's genuinely hard to define or measure. It's widely agreed to be audience-dependent (echoing
  the "social" property from [[interpretability]]'s human-friendly-explanations discussion). Candidate proxies
  include the raw size of the explanation (number of non-zero-weight features in a linear model, number of
  rules in a rule list) or testing empirically how well people can predict the underlying model's behavior
  after seeing the explanation. The comprehensibility of the underlying *features* used in the explanation
  matters too — an explanation built on a complex engineered transformation of the raw inputs is less
  comprehensible than one built on the original, directly meaningful features, even if the math is identical.
- **Certainty** — whether the explanation reflects the model's own confidence in its prediction. Many models
  output a bare prediction with no accompanying confidence statement — is a 4% predicted cancer probability for
  one patient exactly as certain as a 4% probability for a different patient with different feature values? An
  explanation that surfaces the model's own certainty is far more useful than one that doesn't. There's a
  second layer here too: the explanation itself, especially when it's an estimate derived from sampled or
  perturbed data, carries its own uncertainty, which is a distinct and separately relevant property of the
  explanation.
- **Degree of importance** — within a single explanation, how clearly the relative importance of its parts is
  conveyed. Molnar's example: if a decision rule with several conditions is given as the explanation for one
  prediction, is it clear which condition mattered most, or are all conditions presented as equally load-bearing
  even when they weren't?
- **Novelty** — whether the instance being explained comes from a region of the input space far from the
  training distribution. If so, the underlying model itself may be unreliable there, making any explanation of
  it correspondingly suspect. Novelty is closely tied to certainty: the further an instance is from training
  data, the more likely the model's confidence (and by extension the explanation's reliability) should be
  discounted.
- **Representativeness** — how many instances a given explanation actually covers. Some explanations cover the
  whole model at once (interpreting the weights of a linear regression model describes every prediction the
  model will ever make), while others cover only a single prediction ([[shapley-values]], by construction, only
  ever describes one instance at a time).

## Why this chapter matters for the rest of the wiki

Every method page in `wiki/methods/` implicitly invites being checked against this full list — a method that
scores high on expressive power but zero on stability, or high fidelity but low comprehensibility, is a real,
specific, *nameable* trade-off rather than a vague complaint, and naming it this precisely is exactly what this
chapter is for. Treat this page as the formal toolkit, and [[interpretability]]'s seven human-friendly-
explanation properties (contrastive, selected, social, abnormal-focused, truthful/fidelity, prior-consistent,
general/probable) as the informal, human-facing version of essentially the same underlying question — this
chapter formalizes them into things you can actually try to measure.

## Related
- [[interpretability]] — the seven human-friendly-explanation properties this chapter formalizes
- [[fidelity]] — expanded treatment of the fidelity/accuracy distinction raised here
- [[rashomon-effect]] — revisited here as the "consistency" property
- [[methods-overview]] — introduces the Rashomon effect and the full method taxonomy
- [[lime]] — canonical example of a method with only local fidelity and a sampling-driven stability problem
- [[shapley-values]] — canonical example of an explanation whose representativeness is a single instance
- [[surrogate-models]] — plausibly the most portable, lowest-translucency method covered in the book
