---
title: The Future of Interpretability
category: concepts
chapter: 34
status: fleshed-out
tags: [automation, misspecification, model-agnostic, forecasting]
updated: 2026-07-23
---


# The Future of Interpretability

Source: Ch. 34 of the book ([raw](https://christophm.github.io/interpretable-ml-book/future.html), [original](https://christophm.github.io/interpretable-ml-book/future.html))

The book's closing, explicitly speculative chapter — Molnar frames it as a subjective mental exercise, not a
forecast to be taken as settled fact. The argument rests on three premises and one mediating claim that
connects them.

## Three premises

**Digitization: any interesting information will eventually be digitized.** Electronic cash, e-books, sensor
data about environments, human behavior, and industrial processes — Molnar sees this as driven by cheap
computing/sensors/storage, winner-take-all scaling effects, new business models, modular value chains, and
ongoing cost pressure, among other forces.

**Automation: whenever automating a task costs less over time than performing it manually, it will be
automated.** This isn't new to computing — the loom and the steam engine both automated physical labor long
before software existed — but computers push automation much further: for-loops, spreadsheet macros, automated
email responses, ticket machines replacing cashiers, washing machines replacing hand-laundering, standing
orders replacing manual bill payment. Automating a task frees up time and money, which creates a large and
durable economic incentive to keep automating more. Molnar points to language translation, driving, and even
scientific discovery as domains currently in the process of being automated to varying degrees.

**Misspecification: we cannot perfectly specify a real-world goal with all its constraints.** Molnar's
illustration is the literal-genie thought experiment: wish to be "the richest person in the world" and you get
it — but as a side effect the currency you hold crashes from the inflation your own wealth causes; wish to "be
happy for the rest of your life" and the genie makes you happy for five minutes, then kills you, technically
satisfying the wish; wish for "world peace" and the genie kills every human, since a world with no people has no
conflict. We routinely specify goals incorrectly, either because we don't know all the relevant constraints or
because we can't measure them. His non-fictional example: a corporation's stated goal is simply to earn money
for shareholders, but that specification alone doesn't capture the fuller goal we actually want a corporation to
pursue — we don't want it achieved by killing people, poisoning rivers, or printing counterfeit currency — which
is exactly why an entire apparatus of laws, regulations, sanctions, compliance procedures, and labor unions
exists to patch the gaps in that original, incomplete specification after the fact. He also recommends playing
*Paperclips* (a browser game where you control a machine whose only goal is maximizing paperclip production) as
a visceral, personally-experienced version of the same failure mode, warning it's addictive and that "things get
out of control really fast." In machine learning specifically, the sources of goal misspecification are
concrete and familiar: imperfect data abstractions (biased populations, measurement error), unconstrained loss
functions, missing knowledge of real-world constraints, and distribution shift between training and deployment
data.

**The mediating claim.** Digitization drives automation; automation collides head-on with misspecification
(the more you automate, the more consequential an unnoticed gap in your goal specification becomes); and
Molnar's central bet is that this collision is mediated, at least partially, by interpretation methods — they
are the tool that surfaces when an automated system is quietly optimizing the wrong thing. This is the same
premise dramatized in [[story-time]]'s "Fermi's Paperclips," where an unconstrained optimization goal, chased
without interpretability or correction, ends in planetary collapse.

## Predictions about machine learning generally

Molnar opens with a deliberately unglamorous observation: despite genuinely impressive research output, he's
found it's often difficult in practice to integrate ML tools into existing organizational processes and
products — not because it's technically impossible, but because institutions are slow to catch up. He describes
companies opening "AI labs" and hiring data scientists during the current hype cycle, only for those hires to
sit idle for months because the company's data isn't even in a usable form, or because media-driven
expectations of what AI can do are impossible for any real team to meet, or simply because nobody has figured
out how to fit a data science function into the existing org chart. From this he draws his first prediction:
**machine learning will grow up slowly but steadily** — digitization keeps advancing and the economic pull
toward automation doesn't go away, so despite a slow and uneven path, ML keeps migrating from pure research
into real business processes and products. He argues the field needs better ways to explain to non-experts
which problems are even usefully framed as ML problems in the first place — he knows highly-paid data
scientists doing what amounts to Excel calculations and classic BI reporting instead of applying ML at all —
and expects ML to keep getting easier to use, citing the rise of "ML as a service" cloud offerings as an early
sign of that trend.

Once ML has matured past that toddler stage, his next prediction is that **machine learning will fuel a lot of
things**: per the same "whatever can be automated will be automated" logic, any task that can be reformulated
as a prediction problem will increasingly be solved with ML. He lists concrete domains already underway:
document sorting/decision-making (insurance, legal, consulting), credit-application decisions, drug discovery,
assembly-line quality control, self-driving cars, disease diagnosis, and even translation (he notes he
personally used DeepL, a neural-network translation service, to refine sentences in this very book by
round-tripping them through German). But he's explicit that the breakthrough enabling all of this isn't only
better hardware, more data, or better software — it's also that **interpretability tools will catalyze ML
adoption** in their own right. Because a goal can never be perfectly specified, interpretable ML becomes
necessary to close the resulting gap between the stated and the actual goal, and Molnar reports anecdotal
evidence that many people avoid ML specifically because they can't explain the resulting models to others —
interpretability, in his view, directly unlocks adoption among organizations and people who need some baseline
of transparency, whether for legal reasons, risk aversion, or a genuine desire to understand the task better.
He adds a structural reason interpretability specifically becomes more necessary as ML spreads: automating the
modeling process moves humans further away from direct contact with the data and the underlying task, which
raises the risk of undetected problems in experimental design, training-distribution choice, sampling, data
encoding, and feature engineering — interpretation tools are what make those problems detectable at all.

## Predictions about interpretability specifically

**The focus will be on model-agnostic interpretability tools.** Molnar's reasoning is architectural:
interpretability is much easier to automate once it's decoupled from the specific model being interpreted (see
[[methods-overview]]'s discussion of the modeling-layer/interpretation-layer split), because you can swap the
underlying model or swap the interpretation method independently of one another. That modularity is what lets
model-agnostic methods scale in a way tightly coupled by-design approaches can't, which is why he bets
model-agnostic tooling becomes dominant over the long term — though he's careful to say intrinsically
interpretable methods won't disappear, just that they won't be where the field's center of mass ends up.

**Machine learning will be automated, and interpretability along with it.** AutoML — automated feature
engineering and selection, automated hyperparameter search, automated model comparison and ensembling — is
already a visible trend, and because model-agnostic interpretation methods can be applied to *any* resulting
model, the interpretation step can be automated right alongside the modeling step: automatically compute
feature importance, plot a PDP, fit a surrogate model, all without a human in the loop for that part. Molnar
imagines a natural extension of this: upload a dataset, specify the prediction goal, and get both the best model
*and* a full battery of its interpretations at the push of one button — noting that early products doing exactly
this already exist, and that for many applications this level of automation will simply be sufficient. But he's
explicit that *interpreting* the automatically-generated interpretations still requires a person — his analogy
is that anyone today can build a website without knowing HTML, CSS, or JavaScript, and yet web developers still
have jobs; he expects the same pattern for ML: broadly accessible no-code training, alongside continued demand
for people who actually understand what's happening underneath.

**"We do not analyze data, we analyze models."** This is Molnar's most provocative reframe. He argues, with
deliberate exaggeration, that raw data is useless in itself — what you actually care about is the knowledge
contained in it, and interpretable ML is a powerful way to distill that knowledge out. He points out that most
established statistical analysis tools are already, in a real sense, "analyzing a model" rather than raw data,
just a model built on explicit distributional assumptions: Student's t-test, GLMs adjusted for confounders,
ANOVA, and the Pearson correlation coefficient (itself closely related to a standardized linear regression
coefficient) are all examples. His question is why the field should keep leaning on distribution-based
assumption-heavy models at all, given that those assumptions are usually wrong (unless you believe the world is
mostly Gaussian), hard to check, inflexible, and hard to automate — and given that assumption-based models
typically lose to black-box ML on large datasets specifically (he notes the reverse holds on *small* datasets,
where good assumptions genuinely help). As digitization keeps producing ever-larger datasets, the case for
black-box modeling plus interpretability tooling — approximating reality as closely as possible without
overfitting, rather than assuming a distributional form — gets stronger. His concrete bet is that the field will
end up rebuilding the entire classical statistical toolkit (hypothesis tests, confidence intervals, interaction
measures, p-values, prediction intervals) for black-box models rather than assumption-laden parametric ones,
and he argues this is already underway: [[permutation-feature-importance|permutation feature importance]] is
already the black-box analogue of a standardized regression coefficient as a feature-importance measure, and
[[partial-dependence-plot|the partial dependence plot]] is the generalized analogue of a linear coefficient's
marginal effect. What's still missing, by his own account, is a proper statistical-testing framework (e.g., "is
model A really better than model B" in a hypothesis-testing sense) for arbitrary black-box models.

**Data scientists will partly automate themselves out of routine work.** Once tasks are well-defined enough to
have established processes and routines around them — which Molnar concedes mostly doesn't exist yet, though
the field is actively building toward it — automation eats into what data scientists spend their time on, the
same pattern automation has always followed elsewhere.

**Robots and programs will explain themselves directly to the people affected by their decisions**, not just to
the engineers who built them. Molnar gives three concrete, user-facing examples of what this looks like: a
self-driving car reporting why it braked abruptly ("70% probability that a kid will cross the road"), a credit
system explaining a rejection directly to a bank employee ("applicant has too many credit cards and unstable
employment"), and a robot arm explaining why it diverted an item into the reject bin ("the item has a crack at
the bottom"). This is a meaningful shift in who interpretability is *for* — from a debugging tool aimed at the
people who built the system to a user-facing product feature aimed at the people the system's decisions land on,
closing the loop back to the "social acceptance" driver from [[interpretability]].

Molnar closes the book without pretending any of this is settled: it's speculation, and the invitation is to
form your own opinion and keep learning.

## Related
- [[story-time]] — "Fermi's Paperclips" dramatizes the misspecification premise this chapter opens with
- [[goals-of-interpretability]] — the "justify" goal, extended here to industry-wide adoption dynamics
- [[methods-overview]] — the model-agnostic vs. by-design split this chapter bets on resolving toward agnostic
- [[permutation-feature-importance]] — cited as the black-box analogue of a regression coefficient
- [[partial-dependence-plot]] — cited as the generalized analogue of a linear marginal effect
- [[interpretability]] — the social-acceptance driver this chapter extends into "systems explaining themselves to users"
