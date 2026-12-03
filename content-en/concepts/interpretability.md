---
title: Interpretability
category: concepts
chapter: 2
status: fleshed-out
tags: [definitions, explanation-theory, human-friendly-explanations]
updated: 2026-12-03
---


# Interpretability

Source: Ch. 2 of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch02), [original](https://christophm.github.io/interpretable-ml-book/interpretability.html))

## Core definitions

Molnar deliberately declines to give one crisp mathematical definition — the field itself hasn't converged on
one — but anchors the discussion on two he likes:

- **Biran & Cotton (2017) / Miller (2019)**: "Interpretability is the degree to which a human can understand
  the cause of a decision."
- **Kim, Khanna & Koyejo (2016)**: "a method is interpretable if a user can correctly and efficiently predict
  the method's results."

The first definition is about understanding *causes* behind a specific decision; the second is about a
human's ability to *predict the method's behavior* in general, before seeing any particular output. They're
subtly different lenses, and both keep showing up implicitly in later chapters: simulatability-style
arguments (can a person mentally run the model on a new input and guess the output?) echo the second
definition, while attribution methods like Shapley values / SHAP are justified more in terms of the first —
they aim to expose *why* this particular prediction came out the way it did. A third definition worth keeping
in mind, from Murdoch et al. (2019), frames the whole enterprise more broadly as "the extraction of relevant
knowledge from a machine-learning model concerning relationships either contained in data or learned by the
model" — useful because it doesn't presuppose a single prediction is even the unit of analysis.

**Interpretability vs. explainability.** The field can't agree on a clean split between these two words either
(Flora et al. 2022), but Molnar adopts Roscher et al.'s (2020) version: *interpretability* is about mapping an
abstract concept from the model into an understandable form; *explainability* is a stronger notion that
requires interpretability *plus* additional context. In practice, "explanation" tends to get used specifically
for local methods — explaining one prediction — while "interpretability" is the broader umbrella term covering
both local and global understanding. Molnar treats the terminology as genuinely fuzzy and, from this chapter
on, mostly uses the words interchangeably rather than pretending the field has settled the question.

## Why interpretability matters

The chapter's organizing idea is a quote from Doshi-Velez and Kim (2017): "a single metric, such as
classification accuracy, is an incomplete description of most real-world tasks." If a model performs well on
a held-out test set, why not just trust it and skip asking *why* it made any given decision? Sometimes you
genuinely can — Molnar is explicit that in low-risk settings, or settings with a long proven track record
(a movie recommender, mature OCR software), the *what* is enough and paying for interpretability with a
potential performance hit isn't worth it. But in many cases the "why" matters because your original problem
was never fully captured by the loss function you optimized — what Doshi-Velez and Kim call an
**incompleteness in problem formalization**. Seven distinct drivers push interpretability demand past that
incompleteness, and each deserves its own weight rather than being read as interchangeable bullet points:

**Human curiosity and learning.** People maintain a mental model of their environment and update it by finding
explanations whenever something unexpected happens — that's a basic mode of human learning, not something
specific to ML. The problem is that when opaque models are used as the primary analytical tool in a scientific
field, this loop breaks: the model spits out predictions, but if it can't explain *why*, the underlying
scientific finding never actually reaches the humans doing the science. The knowledge is latent in the model's
weights but never gets extracted into something a researcher can learn from and build on.

**Finding meaning in the world.** Closely related to curiosity but distinct: humans have a deep-seated need to
harmonize contradictions and inconsistencies in their knowledge structures, not just to satisfy curiosity in
the abstract. The more a machine's decision affects someone's actual life — a loan rejection is Molnar's
example — the more urgently that person needs the decision to make sense within their existing understanding
of the world, or they experience it as arbitrary and unjust regardless of whether it was statistically sound.
The same need shows up in far lower-stakes settings too: Molnar's other example is algorithmic product
recommendation (Fig. 2.1 in the book — "frequently bought together" suggestions). Seeing that gloves are
recommended because a winter hat is already in the cart, or that a movie is suggested because other users who
liked the same films enjoyed it, satisfies exactly this need for a coherent story, even when nothing of
substance is actually at stake.

**The goal of science.** Many scientific disciplines are shifting toward machine learning as their primary
analytic tool. But the goal of science is to gain knowledge about the world, not merely to generate accurate
predictions. When large datasets and black-box models are the main instrument, the *model itself* — rather
than the raw data — quietly becomes the actual repository of scientific knowledge. Interpretability is what
lets that knowledge be pulled back out of the model and into the scientific literature, rather than staying
trapped as an uninspectable set of weights.

**Safety.** ML systems increasingly perform real-world tasks with real consequences, which demands safety
testing that a black box can't support. Molnar's example: a self-driving car's cyclist-detection system.
An explanation of the detector's behavior can reveal dangerous edge cases before they cause harm in the
field — for instance, a bicycle with side bags that partially occlude the wheels, which might confuse a
detector trained mostly on bikes without panniers. Without interpretability, you only discover that edge case
after it causes an accident.

**Detecting bias.** Models absorb whatever biases live in their training data, whether or not anyone intended
them to. Interpretability is a practical debugging tool for surfacing this: Molnar's example is a
credit-approval model that ends up discriminating against a historically disenfranchised group, even though
nothing in the loss function ever explicitly encoded that outcome — the discrimination is learned incidentally
from biased historical data, and only interpretability reveals that it's happening at all.

**Social acceptance and social interaction.** Integrating machines into daily life requires a degree of social
buy-in that raw accuracy doesn't provide. Humans naturally attribute beliefs, intentions, and agency to
objects and other agents — a tendency documented experimentally back in 1944 (Heider and Simmel, showing
people ascribe intentions even to simple moving geometric shapes) — and a machine that can explain its
behavior is more readily accepted socially than one that can't. Related but distinct: explanations are
themselves used to *manage* social interactions, not just inform them — by creating shared meaning between
explainer and explainee, an explanation shapes the recipient's emotions and beliefs. This opens a subtle
misalignment: the machine's implicit goal in giving an explanation (build trust, get the human to accept the
decision) is not necessarily the same as the recipient's goal (actually understand what happened) — a good
explanation is expected to serve both, but they can pull in different directions. Molnar's own running
example makes both halves concrete: "Doge," his robot vacuum cleaner (Fig. 2.2). He readily attributes
intentions to it ("Doge wants to keep cleaning, but asks me for help because it got stuck"), echoing the
Heider-and-Simmel effect, and he trusts and accepts it more because it explains its mishaps instead of just
stopping silently — telling him it got stuck because it needs an even surface. That explanation is also only
*partial*: the full causal story might include a low battery, a faulty wheel, and a navigation bug that sends
it back to the same spot — but the short, selective version was still enough to build trust and create shared
meaning around the accident, exactly the misalignment described above between "explain enough to be trusted"
and "explain everything that actually happened."

**Debugging and auditing.** Machine learning models can only be debugged and audited once they can be
interpreted — and this matters even in low-risk settings like movie recommendations, both during development
and after deployment, not only in regulated or safety-critical ones. When something goes wrong in production,
interpretability is what lets you find out why and fix it, rather than just observing that accuracy quietly
dropped. Molnar's example is a husky-versus-wolf image classifier that misclassified some huskies as wolves:
applying an interpretable method revealed the model wasn't using fur, ears, or snout shape at all, but the
presence of snow in the background. That was a real pattern in the (biased) training data, but not a feature
that should drive wolf-vs-husky classification in general use. Without an interpretable explanation, this
failure mode would have stayed invisible — read as a mysterious accuracy gap rather than a traceable, fixable
cause (the same example [[lime]] uses to motivate local surrogate explanations).

Beyond these seven drivers, interpretability also makes it far easier to check five further properties a
performance metric alone can't verify (Doshi-Velez and Kim 2017): **fairness** (are predictions unbiased and
non-discriminatory toward underrepresented groups), **privacy** (is sensitive information in the training data
actually protected), **reliability/robustness** (do small input perturbations cause disproportionately large
prediction swings), **causality** (did the model pick up genuinely causal relationships rather than spurious
correlations), and **trust** (people find it easier to trust a system that can account for itself). See
[[fidelity]] for a related but distinct notion — how *truthful* a given explanation is to what the model
actually did, as opposed to whether the model itself is trustworthy.

### Sometimes we don't need interpretability

Interpretability is not automatically required everywhere. Molnar names three situations where it can
reasonably be skipped: when the **model has no significant real-world impact** (a low-stakes side project, a
toy recommender), when the **problem is already well studied** and the model class has a long, proven track
record (mature OCR is his example — nobody demands an explanation for why a character-recognition system read
a particular letter correctly), and — the more counterintuitive case — when interpretability would let people
**game the system**. Credit-scoring models are the standard example: if applicants know exactly which proxy
features drive their score, they have an incentive to manipulate those proxies rather than genuinely become
more creditworthy. The canonical cautionary tale here is **Google Flu Trends**, a system that correlated search
query patterns with real flu outbreaks. It worked well for a while, but the relationship was never causal —
just a correlation between search behavior and illness — and it collapsed once query patterns shifted (partly
because Google itself changed related products and search suggestions), producing wildly inaccurate estimates
right when the system had become trusted. The general lesson Molnar draws: wherever possible, prefer models
built on causal features over ones built on gameable or merely correlated proxies, precisely because
correlational shortcuts are the ones most likely to break silently.

## Human-friendly explanations

Having covered *why* interpretability matters, the chapter turns to *what actually counts as a good
explanation* to a human — drawing heavily on Miller's (2017) survey of the humanities and social-science
literature on how people explain and understand events, which turns out to differ substantially from what
a completeness-obsessed engineer might build. Two general observations frame everything that follows: people
prefer short explanations citing only one or two causes, contrasting the actual situation against one where
the event wouldn't have happened; and explanations are fundamentally social interactions between an explainer
and an explainee, so the surrounding social context shapes what even counts as a satisfying explanation. An
explanation, in this framing, is simply **the answer to a why-question** — and the relevant why-questions for
interpretable ML are everyday ones ("why was my loan rejected?"), not grand scientific or philosophical ones.

Seven properties emerge from this literature, and each is worth its own paragraph rather than a passing
mention, because each has a direct, specific implication for how interpretability methods should be designed:

1. **Contrastive.** Per Lipton (1990), humans rarely ask "why did this happen" in isolation — they ask "why
   did this happen *instead of that*." This is an inherently counterfactual framing: how would the prediction
   have come out if the input had been different? Contrastive explanations are demonstrably easier for people
   to follow than attempts at a complete causal account. The implication for interpretable ML is not to chase
   completeness at all, but to contrast the actual prediction against a reference instance — real or
   artificial — which is the conceptual root of [[counterfactual-explanations]] and of prototype-based
   explanation more broadly; picking the right reference point is itself an application- and user-dependent
   choice, not a fixed procedure.
2. **Selected.** People expect one to three causes, never the full causal chain, even when they know the
   underlying reality is more tangled than that. The implication: a good explanation method should actively
   compress down to a handful of reasons rather than reporting every feature's contribution with equal
   billing, even at the cost of leaving out details that are technically part of the causal story.
3. **Social.** The content and framing of an explanation depend heavily on the audience — a technically precise
   explanation of a blockchain transaction and an explanation of the same event to a grandmother are not the
   same explanation, even though the underlying facts are identical. The implication is that interpretability
   work should tailor explanations to the specific social context and target audience of an application, and,
   where it genuinely matters, involve people who study communication and cognition (psychologists,
   sociologists) rather than treating explanation design as a purely technical problem.
4. **Focused on the abnormal.** Per Kahneman and Tversky's (1982) work on the simulation heuristic, a rare or
   low-probability cause that nevertheless occurred makes for a better explanation than a "normal" cause of
   equal statistical influence. The implication: if an input feature took an abnormal value (a rare category,
   an unusual reading) and it influenced the prediction, it deserves to be surfaced in the explanation even if
   a "normal" feature contributed no less to the actual computation.
5. **Truthful.** What ML formally calls **fidelity** — how well an explanation matches what the model actually
   did — matters to humans, but Miller's survey suggests it's actually valued *less* than selectivity,
   contrast, and social fit. The implication is double-edged: an explanation should still be as truthful as
   possible (it should generalize to similar cases, not just flatter the current one), but designers should
   expect that people will often prefer a short, socially satisfying story over a maximally faithful one — a
   real tension, not just a nice-to-have caveat.
6. **Consistent with prior beliefs.** Per confirmation bias (Nickerson 1998), explanations that align with
   what the explainee already believed are received as "good" more readily than equally accurate explanations
   that contradict prior beliefs. This is hard to reconcile with pure predictive performance — Molnar's
   example is enforcing **monotonicity constraints** (forcing a feature to only ever push the prediction in
   one consistent direction), which can trade away some accuracy specifically to keep the model's behavior
   aligned with what domain experts already expect.
7. **General and probable.** A cause that explains many events at once is a better explanation than one that
   only explains this single case — *unless* an abnormal cause (property 4) is present, in which case
   abnormality wins out over generality. The implication is that generality can be operationalized as a
   feature's **support** — the fraction of instances an explanation's reasoning actually applies to — an idea
   that recurs throughout the book's rule-based methods.

These seven properties form a genuinely useful checklist to reapply to *every* explanation method covered
later in the book — LIME, SHAP, counterfactuals, anchors, and so on. The question worth asking each time is
not just "is this technically faithful to the model," but "does this actually look like something a human
would recognize and accept as a good explanation" — those are not the same question, and the gap between them
is most of what this chapter is about.

## Related
- [[fidelity]] — the formal ML notion of explanation truthfulness introduced in this chapter
- [[introduction]] — Ch. 1, the book's map; sets up why interpretability gets its own chapter before any method
- [[goals-of-interpretability]] — Ch. 3, turns "why interpretability matters" into three concrete goals
- [[methods-overview]] — Ch. 4, the method taxonomy that operationalizes this chapter's definitions
- [[evaluation]] — Ch. 32, formalizes the seven human-friendly-explanation properties listed above into measurable method/explanation properties
- [[story-time]] — Ch. 33, fictional vignettes dramatizing the safety/debugging/social-acceptance drivers above
- [[counterfactual-explanations]] — the method most directly grounded in the "contrastive" property
- [[black-box]] — the term this chapter's whole discussion of trust and interpretability is implicitly defined against
- [[lime]] — traces back to the same husky-vs-wolf debugging example used above
- [[about-the-book]] — the book's own framing of why it exists, one level up from this chapter's framing of why interpretability matters

## Changes 2026-12-03
`raw/book/02-interpretability.md` was re-fetched in full (the previous raw copy was only ~33% of the chapter,
kept at `raw/book/_superseded/02-interpretability.condensed-2026-07-23.md`). This page was re-synthesized
against the complete chapter. What changed:

- Added a **seventh driver**, "Debugging and auditing" (the husky-vs-wolf/snow-background example), which the
  condensed source had dropped entirely.
- Added Molnar's two running illustrative examples that the condensed source lacked: the product-recommendation
  example (Fig. 2.1, under "finding meaning in the world") and the "Doge" robot-vacuum example (Fig. 2.2, under
  "social acceptance and social interaction").
- The traits list (fairness/privacy/robustness/causality/trust), the "sometimes we don't need interpretability"
  section (including manipulation/gaming and Google Flu Trends), and the seven human-friendly-explanation
  properties were checked against the full chapter and found already accurate — no corrections needed there,
  only the additions above.
