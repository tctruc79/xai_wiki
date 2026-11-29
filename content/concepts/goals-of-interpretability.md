---
title: Goals of Interpretability
category: concepts
chapter: 3
status: fleshed-out
tags: [motivation, stakeholders, recourse]
updated: 2026-07-23
---


# Goals of Interpretability

Source: Ch. 3 of the book ([raw](https://christophm.github.io/interpretable-ml-book/goals.html), [original](https://christophm.github.io/interpretable-ml-book/goals.html))

Where [[interpretability]] (Ch. 2) asks "why does interpretability matter at all," this chapter asks a more
operational question: **what specifically are you trying to get out of an interpretability method** before
you pick one? Molnar is explicit that interpretability is never an end in itself, only a means to an end, and
that different ends call for different tools. Inspired by Adadi and Berrada (2018), he groups the possible
ends into three goals — a taxonomy this wiki should reuse whenever weighing which method fits a use case. He
also notes candidly that researchers proposing new interpretable models or methods rarely say which of these
goals their method actually serves, and that he himself didn't add this chapter until the book's third
edition — the goals framing is a relatively late addition to how the field talks about itself.

## The three goals

**1. Improve the model.** Interpretability here is a debugging tool, and the natural first step whenever you
adopt this goal is to check your performance metrics before assuming interpretability is even the right lever
to pull. The clearest case is catching Clever Hans-style shortcuts (see [[introduction]]) — models that latch
onto spurious but predictive correlations, like the wolf-vs-dog classifier keying off snow. Crucially, these
shortcuts usually don't lower measured performance; they can even improve it, which is exactly why you need
interpretability rather than a validation score to catch them. Molnar cites a healthcare example from Caruana
et al. (2015): a model trained to predict pneumonia mortality risk learned that asthma patients arriving at
the emergency room were *less* likely to die of pneumonia — the literal opposite of established medical
knowledge, since asthma is a known risk factor. Investigators only caught this because the model itself was
interpretable: it turned out asthma patients were routinely treated earlier and more aggressively with
antibiotics, so they really did have lower pneumonia mortality in the training data — but only because of a
downstream treatment decision the model had no feature for. The model wasn't wrong about the correlation; it
was dangerously wrong about what to *do* with it, since deploying that model as a triage tool would deprioritize
exactly the patients who most needed aggressive treatment. Beyond catching outright bugs, "improve the model"
also covers finding data-processing errors — feature effects that contradict domain knowledge often mean a
target class got flipped, or a supposedly important feature you know should matter turns out unused because
of an upstream feature-engineering mistake — and even active feature-engineering ideas: Molnar recounts a
water-supply forecasting competition where inspecting feature importance revealed that snow in the surrounding
mountains was the single most important predictor, which led him to seek out better snow data sources
specifically, ultimately improving the model's performance.

**2. Justify the model and predictions.** Interpretability here is a communication tool aimed at a specific
audience, and Molnar frames the relevant audiences using Tomsett et al.'s (2018) stakeholder typology, which
is worth knowing in full because different stakeholders want genuinely different kinds and depths of
justification: **creators** build and train the system; **operators** interact with it directly day to day;
**executors** make decisions based on its outputs; **decision subjects** are the people affected by those
decisions; **auditors** investigate and audit the system after the fact; and **data subjects** are the people
whose data the model was trained on in the first place — often a different group from the decision subjects.
Molnar's own worked example: in a water-supply forecasting competition, a deliverable was explanatory reports
aimed at hydrologists and government officials (executors) who had to act on the forecasts — say, issuing
drought contingency plans off the back of a predicted unusually low water supply. Rather than blindly trusting
a number, a decision-maker wants to check the reasoning behind it, and if the explanation conflicts with their
domain knowledge, that's exactly the signal that should trigger further investigation rather than automatic
compliance. This is also where **[[recourse]]** lives as a concept: if a loan application is rejected by an ML
system, the rejected applicant (a decision subject) can only meaningfully contest that rejection if there is
some justification for why it happened — contesting a decision you cannot understand is not really possible,
which is the seed of the entire [[counterfactual-explanations]] method family (what would need to change for
the decision to flip?). A separate but related case is regulatory approval: a company building a medical
device that relies on machine learning has to satisfy auditors that the model works as intended, not just that
the device as a whole is safe — interpretability becomes part of the evidence package regardless of whether
anyone on the engineering team personally "needs" it for debugging purposes.

**3. Discover insights.** Here interpretability is a scientific and analytical tool in its own right, not just
a support function for prediction or justification. Models aren't only used to make individual predictions —
they can also be used to study the relationship between features and an outcome, in which case the prediction
itself is almost beside the point; what you actually want is the relationship the model learned. Molnar's
churn-model example returns here from a different angle than in Ch. 2: a marketing team relying on a churn
model to plan campaigns can't design an effective response without knowing *why* a customer is predicted to
leave, since the right intervention depends entirely on the cause. He also cites a genuine scientific
application: Zhang et al. (2019) used random forests to predict almond orchard yields from fertilizer use and
other variables, but the prediction itself wasn't the deliverable — the researchers used interpretability
methods to extract how each feature, including fertilizer, actually affected predicted yield, since a bare
prediction function tells you nothing about the underlying agronomic relationships. This goal is the most
direct link to how [[data-and-models]] frames models as stand-ins for the world, and it's exactly where
correlational shortcuts are most dangerous: an "insight" extracted from a Clever Hans model isn't a shortcut
that merely underperforms, it's a false belief about how the world actually works, dressed up as a data-driven
finding. (Molnar flags that using ML in science well is a deeper philosophical question than fits in this
chapter, and points to a companion book he co-wrote with Timo Freiesleben, freely readable at
ml-science-book.com, for the fuller treatment.) Interpretability under this goal isn't limited to learning
about the data, either — it's equally used to learn about the *model itself*, such as studying which visual
concepts individual neurons in a convolutional neural network respond to.

## Why this matters for method choice

The book's implicit claim — made explicit once you reach [[methods-overview]] — is that **no single method
scores well on all three goals at once**. Attribution methods like SHAP are genuinely useful for justification,
but the fact that they're themselves an added approximation layer on top of the underlying model makes them
weaker candidates for high-stakes justification, per Rudin's critique that high-stakes decisions should favor
inherently interpretable models over post-hoc explanations of black boxes. Intrinsically interpretable models,
meanwhile, are strong for the "discover insights" goal only if you're willing to argue that the model's
structure actually reflects reality — a nontrivial statistical claim, and one that gets harder to defend the
moment a more accurate but structurally different black-box model exists, since you'd then have to justify why
your simpler, worse-performing model is the one that tells the truth about the world. Practically, the
recommended workflow is: identify which of the three goals you actually have *first*, and let that goal filter
which branch of the [[methods-overview]] taxonomy you even look at — not the reverse of picking a popular
method and hoping it happens to serve your goal.

## Related
- [[interpretability]] — the broader "why" this chapter operationalizes into three goals
- [[introduction]] — the Clever Hans example this chapter reuses for "improve the model"
- [[methods-overview]] — the method taxonomy that goal-matching should draw from
- [[counterfactual-explanations]] — the method most directly tied to "recourse"
- [[stakeholder]] — the Tomsett typology introduced here, expanded on its own page
- [[recourse]] — expanded treatment of the recourse concept introduced here
- [[data-and-models]] — the running examples ("discover insights" via almond yield / feature effects)
- [[shap]] — the attribution method whose justification role is weakened by Rudin's high-stakes critique
