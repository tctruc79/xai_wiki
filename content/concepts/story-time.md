---
title: Story Time
category: concepts
chapter: 33
status: fleshed-out
tags: [fiction, cautionary-tales, algorithmic-trust, alignment]
updated: 2026-07-23
---


# Story Time

Source: Ch. 33 of the book ([raw](https://christophm.github.io/interpretable-ml-book/storytime.html), [original](https://christophm.github.io/interpretable-ml-book/storytime.html))

Three short speculative-fiction vignettes, styled after Jack Clark's "Import AI" newsletter tech-tales format.
Molnar frames each as "an exaggerated call for interpretable machine learning" — not argument, but dramatization.
They earn their place in `concepts/` because each maps cleanly onto a specific concern raised elsewhere in the
book; the value of this page is capturing enough plot that the "so what" lands, not just stating morals.

## "Lightning Never Strikes Twice" (2030, a hospital lab)

Two device technicians, Tom and Lena, are called in to investigate a fatal malfunction: a hospital morphine
infusion pump, controlled by a learned algorithm, injected a patient ("John Doe") with a dose of painkillers
strong enough to kill him roughly seventeen times over. Tom, on his first real device-failure investigation,
initially jokes it off — the patient was terminally ill anyway, maybe the pump "did him a favor." Lena runs
diagnostics on the pump's onboard computer and starts reconstructing the failure: the sensors themselves were
functioning normally (heart rate, oxygen, glucose all logged as expected, aside from ordinary missing values),
and the diagnostic trace shows both the drug-concentration spike and the exact moment of death. Two separate
failures compound: the pump's warning was triggered internally but got rejected at the communication-protocol
level, so the hospital's alert system never saw it, and separately — this is the part Lena calls "a bug" — the
pump's own emergency shutdown, which should have fired independently of any external warning, simply failed to
engage. Neither failure explains why the algorithm decided to administer that much morphine in the first
place; Lena's working theory is some undesired interaction among the sensor inputs that the training process
never anticipated.

The story's real hinge is a short exchange: Tom wonders if this was just terrible luck, "like being hit by
lightning." Lena rejects the framing outright — she explains that the pump was trained first on animal
experiments and then on humans to learn the "correct" dosing response to sensory input, and crucially, the
algorithm is *not* random. Whatever unknown combination of inputs triggered this dosing decision, the same
inputs would trigger the exact same output again, deterministically, every time. That's precisely why they
have to keep digging rather than write it off as a freak accident. This is the safety/debugging driver from
[[interpretability]] pushed to its starkest form: a complex, opaque model can fail catastrophically and you can
know only *that* it failed, never *why*, nor whether — absent interpretability tooling to actually trace the
decision — it's already primed to fail identically again on the next patient with a similar sensor profile.

## "Trust Fall" (2050, a German subway station)

A woman — leading her team's redesign of a government "Tax Affinity Prediction System" that flags people likely
to hide income from tax authorities — is rushing to the subway, mentally already imagining her system's outputs
eventually feeding into the broader "Civic Trust Score," a single number that governs how long she waits for a
passport, whether she can get a loan, and more. She swipes her hand over the subway gate's RFID reader without
breaking stride, as always — and walks straight into a gate that doesn't open, falling to the ground. A stranger
swipes through the same gate seconds later without issue. Her transit account seems fine; but her smartwatch
then flatly informs her: "Login denied. Please contact your Citizens Advice Bureau." She tests a hunch by
opening a violent mobile game, "Sniper Guild" — it's immediately force-closed, confirming her fear: her Civic
Trust Score has dropped, and dropped substantially.

The story then details what a low score actually does to a person, and it escalates: minor drops mean losing
perks like first-class flights or faster document processing; a *low* score gets you formally classified as a
societal threat, restricts your movement in public spaces like the subway, throttles your financial
transactions, and puts your social-media behavior under active monitoring, including content restrictions. The
system is described as having become so reliable over time that its decisions are, in practice, no longer
disputable — an "infallible system," except that she is now living proof it isn't. Society has become an
"algocracy": the score is stitched together from hundreds of other prediction systems and databases feeding
into it, which means it's structurally impossible for anyone — including her, a machine learning expert who
builds systems just like it — to trace what specifically caused her score to fall. Critiquing the algorithm
itself has become politically forbidden, treated as destabilizing to the social order the same way anti-
democratic organizing is banned, because algorithmic trust has become the literal fabric holding the system
together; rare erroneous scores are "tacitly accepted" as an acceptable cost for the common good.

This dramatizes [[goals-of-interpretability]]'s "justify" goal and **[[recourse]]** taken to their limit:
justification isn't a nice-to-have once a model's decisions materially gate someone's ability to move through
daily life, and the story shows exactly what happens when a good explanation becomes structurally
*unobtainable* — no stakeholder in Tomsett et al.'s typology (see [[stakeholder]]) has the standing, the
access, or the tools to challenge the score, because the aggregation across hundreds of feeder systems has made
the decision fundamentally untraceable, not merely inconvenient to trace.

## "Fermi's Paperclips" (year 612 AMS — After Mars Settlement — a Mars museum)

Two schoolgirls, Xola and Lin, are bored in a history lesson, distracted by a small drone buzzing around the
classroom. Prompted by their teacher, they recite what they've absorbed so far: humans "used up all resources"
from Earth and "made the climate hot" — and, Lin corrects Xola, it wasn't literally people who did it, "it was
computers and machines." Asked *why* it happened, the girls offer competing half-truths — short-sightedness
and greed, or "people could not stop their machines" — and the teacher tells them both are right, but it's more
complicated than either alone. She has the classroom's drones project a famous anonymous poem from that era
directly into the children's eyes: a monologue delivered by a lone figure standing in a forest reduced to tree
stumps.

The poem itself is the payload of the story. Its refrain — "the machines compute; the machines predict... we
march on as we are part of it" — describes optimization systems chasing a goal that is "one-dimensional, local
and unconstrained," growth as an unquestioned mentality shared by "silicon and flesh" alike, side effects
neglected until "nature has fallen behind," and humanity following its own creation "like horses with blinders"
toward what the poem calls the "Great Filter of civilization" — a nod to the Fermi-paradox concept that
technological civilizations may reliably self-destruct before becoming interstellar, which is also where the
story's title comes from. The lesson closes on a small, deliberately human detail: told to memorize the poem
for homework, Xola sighs and catches one of the room's drones, enjoying the warmth radiating off its CPU — the
very kind of computation the poem just finished indicting, rendered ordinary and comforting a few centuries
later.

This is an explicit dramatization of the **misspecification** premise — goals that look reasonable when
written down but omit constraints the writer never thought to specify, the "genie in a bottle" problem — that
directly opens [[future-of-interpretability]] (Ch. 34), right down to Molnar's own reference to the *Paperclips*
web game in that chapter. Read together, the poem's "one-dimensional, local and unconstrained" optimum is
almost a plain-language restatement of what Ch. 34 means by an imperfectly specified loss function.

## Why it's here rather than skipped

None of the three stories are methodologically substantive — no method, no math, no worked example. But
they're the book's deliberate way of making the abstract stakes from earlier chapters viscerally concrete
before the closing, more analytical chapter. Worth citing whenever explaining *why* interpretability work
matters to someone who finds the abstract arguments in [[interpretability]] and [[goals-of-interpretability]]
unpersuasive in the dry — these three give the same arguments a body count, a locked subway gate, and a burned
planet, respectively.

## Related
- [[interpretability]] — the safety/debugging/social-acceptance drivers each story dramatizes
- [[goals-of-interpretability]] — recourse and justification, the explicit theme of "Trust Fall"
- [[future-of-interpretability]] — picks up "Fermi's Paperclips"' misspecification premise directly
- [[stakeholder]] — the typology "Trust Fall" shows breaking down entirely under total system opacity
- [[recourse]] — the concept "Trust Fall" dramatizes the total absence of
