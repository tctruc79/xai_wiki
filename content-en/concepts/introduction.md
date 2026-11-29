---
title: Introduction
category: concepts
chapter: 1
status: fleshed-out
tags: [book-structure, clever-hans, trust]
updated: 2026-07-23
---


# Introduction

Source: Ch. 1 of the book ([raw](https://christophm.github.io/interpretable-ml-book/intro.html), [original](https://christophm.github.io/interpretable-ml-book/intro.html))

## The Clever Hans problem

The chapter opens with a real early-1900s episode: a horse named "Clever Hans," owned by trainer Wilhelm
van Osten, appeared to solve arithmetic — asked "what's 2 + 5?" it would tap its hoof seven times. Crowds
were amazed. Investigation eventually showed Hans wasn't doing math at all: he was reading barely perceptible
changes in his questioner's posture and facial expression, and stopped tapping when he sensed the human
expected him to stop. Hans only "worked" when the person asking already knew the answer — the moment the
questioner didn't know it, or was hidden from Hans's view, the horse's accuracy collapsed. The skill was real,
just not the skill anyone assumed.

Molnar's point is that machine learning has its own Clever Hans predictors — models whose apparent competence
comes from a shortcut correlated with the label rather than an understanding of the task, and models that
therefore look perfect on the metrics we usually check. He gives three ML-native cases: a whale-call
classifier that turned out to key off audio-file artifacts (recording-equipment noise patterns) rather than
the calls themselves; an image classifier (Lapuschkin et al. 2019 — the paper that coined the term "Clever
Hans predictor" for ML) that learned to read text watermarks baked into certain training images instead of
learning visual features; and the canonical wolf-vs-dog classifier (Ribeiro, Singh, and Guestrin 2016, the
LIME paper) that had actually learned "snow in the background = wolf," because every wolf photo in its
training set happened to be shot in snow. In every one of these cases, the shortcut did *not* show up as a
drop in test-set accuracy — the whole reason it's dangerous is that it can look like strong performance right
up until deployment on data where the shortcut and the label decouple. This is the chapter's central claim:
**you cannot detect a Clever Hans shortcut from a performance metric alone**, which is exactly why
interpretability is a distinct concern from predictive performance, not a proxy for it or a "nice to have"
once accuracy is good enough.

Molnar broadens this beyond flashy failure cases. A 2023 survey of 1,600 scientists (Van Noorden and Perkel)
found their single biggest worry about using machine learning in research was that it "leads to more reliance
on pattern recognition without understanding" — the concern generalizes past cherry-picked examples into a
default professional anxiety. He also gives a business example: if you build a churn model for a telecom
company, knowing *who* is likely to cancel isn't enough to act well — you also need to know *why*, because
the right intervention differs completely depending on the cause. If churn risk comes from being annoyed by
excessive marketing email, blasting everyone a discount voucher (a generic response to "predicted to churn")
could make things worse. Good predictive performance alone doesn't tell the marketing team what to do.
Finally, he notes an internal-politics angle: many data scientists and statisticians have told him they use
"simpler models" specifically because they couldn't get their manager to sign off on a "black box" model —
raising the obvious follow-up question the whole book is arguing you don't have to answer by fiat: what if you
could have strong predictive performance *and* interpretability, instead of trading one for the other?

## A young field with old roots

Interpretability is not a reaction to deep learning — it's older than most of statistics as we know it.
Linear regression, with its directly-readable coefficients, dates to the early 19th century (Legendre 1806,
Gauss 1877), and the entire classical-statistics tradition grew up around models built to be interpreted:
if you want to claim that drinking alcohol affects cardiovascular risk, you need a model where that claim can
actually be read off a coefficient, not just a black box that predicts risk well. Machine learning took a
different path from the start — more task-driven, more prediction-focused, emphasizing algorithms over
probability distributions, and consequently more willing to produce complex, opaque models. But interpretability
was never entirely absent from ML either: neural networks trace to the 1960s, rule-based ML has been an active
research area since the mid-20th century, and Breiman's 2001 random forest — one of ML's foundational
algorithms — shipped with a built-in feature-importance measure from the start.

What's genuinely new is the *explosion* of the field since around 2015 (Molnar, Casalicchio, and Bischl 2020),
driven especially by **model-agnostic interpretability** — methods that work on any model rather than being
tied to one architecture. New papers on interpreting ML models now appear at a pace no one can fully track, and
Molnar is explicit that this book is not trying to: it deliberately teaches established methods and foundational
concepts rather than chasing the newest arxiv preprint, on the theory that internalizing the basics is what
actually equips a reader to evaluate whatever new method shows up next (his own joke: probably several new
papers were posted in the five minutes since you started this chapter).

## How to read the book

The book is a reference work, not a novel — most chapters describe one method, and Molnar explicitly says you
don't need to read cover to cover. If you're new to the topic, though, he recommends reading three chapters
first, before touching any specific method: [[interpretability]] (Ch. 2, what "interpretable" even means),
[[goals-of-interpretability]] (Ch. 3, why you'd want it), and [[methods-overview]] (Ch. 4, the map of
approaches). These three give you the vocabulary and taxonomy that every later method chapter assumes you
already have.

The book's parts, in order:

| Part | Chapters | Wiki category |
|---|---|---|
| Interpretability definitions & methods overview | 1-5 | concepts |
| Interpretable models | 6-11 | methods (interpretable-model) |
| Local model-agnostic methods | 12-18 | methods (local-agnostic) |
| Global model-agnostic methods | 19-26 | methods (global-agnostic) |
| Methods for neural networks | 27-31 | methods (neural-network) |
| Outlook | 32-34 | concepts |
| Terminology | Appendices | glossary |

This is also why the wiki's own folder split (`concepts/` vs `methods/`, per `CLAUDE.md`) mirrors the book
rather than inventing a new taxonomy — the book's own structure already does the organizing work.

Every method chapter in the book follows a fixed template, and it's worth knowing the template in advance
because it tells you what to expect and where to look for what: (1) a one-paragraph summary of the method,
(2) an intuitive, math-free explanation, (3) the theory — math and algorithm — for a deeper mechanical
understanding, (4) a worked example on one of the book's two running datasets (see [[data-and-models]]),
because Molnar believes a new method is best understood through a concrete example rather than abstractly,
(5) a critical discussion of pros and cons — every chapter is explicitly *not* an advertisement for its
method, but an honest accounting of when it's a poor fit, and (6) a pointer to available software
implementations.

## Related
- [[interpretability]] — Ch. 2, defines the core vocabulary this chapter's map presupposes
- [[goals-of-interpretability]] — Ch. 3, the "why" behind picking a method from the map
- [[methods-overview]] — Ch. 4, the taxonomy itself, in detail
- [[data-and-models]] — Ch. 5, the two datasets/models every method chapter reuses
- [[lime]] — the paper that popularized the wolf-vs-dog snow-background Clever Hans example
