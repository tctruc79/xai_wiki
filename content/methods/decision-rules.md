---
title: Decision Rules
category: methods
subcategory: interpretable-model
chapter: 10
status: fleshed-out
tags: [if-then-rule, oner, sequential-covering, ripper, bayesian-rule-lists, support, sparsity, decision-list, decision-set]
updated: 2026-07-23
---


# Decision Rules

Source: Ch. 10 of the book ([raw](https://christophm.github.io/interpretable-ml-book/rules.html), [original](https://christophm.github.io/interpretable-ml-book/rules.html))

## Core idea

A decision rule is a single IF-THEN statement: a condition (an AND of `feature=value` clauses, at least one, no upper limit) plus a prediction. Molnar calls rules "probably the most interpretable prediction models" — their IF-THEN structure semantically mirrors natural language and everyday reasoning directly, more so than reading [[decision-tree]] paths or [[linear-regression]] coefficients, *provided* the condition is built from intelligible features, stays short (few `feature=value` pairs), and there aren't too many rules overall. Example: `IF size>100 AND garden=1 THEN value=high` — two ANDed conditions in the IF-part, one prediction in the THEN-part.

Two numbers summarize any single rule:

- **Support (coverage)**: the percentage of instances the condition applies to, regardless of whether the prediction is correct. E.g. if 100 of 1,000 houses are big and in a good location, that rule's support is 10%.
- **Accuracy (confidence)**: among the covered instances, the percentage correctly predicted. E.g. if 85 of those 100 covered houses are indeed `value=high`, the rule's accuracy is 85%.

There's a structural trade-off: adding conditions to the IF-part raises accuracy but shrinks support. (Support also recurs directly in [[interpretability]]'s "explanations are general" criterion — a rule that covers more instances is, all else equal, a more useful explanation.)

## Combining multiple rules

A classifier rarely needs just one rule — but combining several introduces two problems: **overlap** (multiple rules apply to the same instance with contradictory predictions) and **no coverage** (no rule applies at all). Two structures resolve overlap differently:

- **Decision list** (ordered): rules are checked top to bottom; the first one whose condition holds wins. Unambiguous by construction.
- **Decision set** (unordered): rules act like a democracy — either mutually exclusive by design, or resolved via majority vote (possibly weighted by each rule's accuracy or another quality measure). Interpretability degrades whenever several rules fire simultaneously, since the reader has to reconcile them.

A **default rule** (typically the most frequent class among instances no other rule covers) plugs the no-coverage gap; adding one makes either structure **exhaustive** (covers the whole feature space).

## Three learning approaches (in the book)

| Algorithm | Idea |
|---|---|
| **OneR** | Uses only the single most-predictive feature; one rule per feature value; a fast, standard baseline |
| **Sequential covering (RIPPER)** | Learn one rule, remove the instances it covers, repeat on what's left ("separate-and-conquer") — builds a decision list incrementally |
| **Bayesian Rule Lists (BRL/SBRL)** | Pre-mine frequent `feature=value` patterns (e.g. via FP-Growth/Apriori), then use Bayesian priors favoring short lists/rules to assemble a decision list from them |

### OneR

OneR ("One Rule," really "one rule *per value* of one feature") continuous features must first be discretized. For every feature, build a cross-table between its values and the outcome; for each value, predict the most frequent class among instances with that value; sum the resulting misclassifications into a total error for that feature. Select the feature with lowest total error and keep its per-value rules. OneR is structurally a [[decision-tree]] with exactly one split — not necessarily binary, since it branches on however many unique values the chosen feature has. Because it always uses every level of the winning feature, OneR covers 100% of the data by construction; a feature with unusually many unique levels can spuriously look great (in the extreme, a feature with one level per training instance would achieve zero training error) — the fix is validating the feature choice on held-out data rather than training error alone. Ties between features with equal total error are broken by taking the first or by comparing chi-squared p-values.

**Worked example** (Molnar's toy house dataset, 10 houses, features `location`/`size`/`pets`): cross-tabulating each feature against `value` gives total errors of 4/10 for `location`, 3/10 for `size`, 4/10 for `pets` — `size` wins, yielding the rule set `IF size=small THEN value=low`, `IF size=medium THEN value=ok`, `IF size=big THEN value=high`. On the real penguin dataset, OneR picks `bill_depth_mm` (discretized into 5 quantile bins) as the best single feature for predicting sex, with accuracy ranging from 100% (deepest-billed bin, all male) down to near chance in the middle bins — illustrating that a OneR rule can be excellent in some regions of feature space and weak in others, since it collapses everything else (like species) into one feature's view.

### Sequential covering (RIPPER)

A general "separate-and-conquer" recipe used by many rule-learning algorithms: learn one rule that covers part of the data, strip out every instance the rule *covers* (regardless of correctness), then learn another rule on what remains, repeating until no data (or another stopping criterion) is left — producing a decision list. For multi-class problems, classes are ordered from rarest to most common; the algorithm treats the current least-common class as "positive" and everything more prevalent as "negative" (one-versus-all), learns and strips rules for it, then moves to the next class; the most common class ends up as the implicit default rule.

Learning a *single* rule is itself a search problem over the space of possible conditions — many strategies exist (hill-climbing, beam search, exhaustive, best-first, stochastic, top-down/bottom-up...). One concrete method: fit a full [[decision-tree]], then beam-search from the root toward the purest node, using the path to that node as the rule's condition and the node's majority class as its prediction.

**RIPPER** (Repeated Incremental Pruning to Produce Error Reduction) is the book's worked sequential-covering algorithm — a more sophisticated variant that adds a rule-pruning post-processing phase, and can run in ordered (decision-list) or unordered (decision-set) mode. On the penguin sex-classification task, RIPPER (via the JRip implementation) produces a short decision list like `(body_mass_g <= 3700) and (bill_depth_mm <= 18.5) => sex=F`, two more conditional rules, then a default `=> sex=M`. On the bike-count task (turned into a classification problem by cutting counts into quartiles), RIPPER surfaces rules built mostly from `cnt_2d_bfr` (recent count) and `temp` thresholds — but Molnar is candid that he doesn't like the result here, since `cnt` and `cnt_2d_bfr` have a genuinely *linear* relationship that step-wise rule conditions represent awkwardly.

### Bayesian Rule Lists (BRL / SBRL)

A two-step recipe: (1) pre-mine frequent `feature=value` patterns (single values or short ANDed combinations) using an algorithm like Apriori or FP-Growth — these don't look at the outcome at all, only at how often patterns co-occur, measured by **support** exactly as defined above; (2) assemble a decision list from a selection of those pre-mined patterns using Bayesian statistics. The Apriori property (any subset of a frequent pattern is itself at least as frequent) lets the mining stay efficient by only extending patterns that are already frequent.

BRL defines a *distribution over decision lists*, combining the data likelihood (how well a list explains $y$, assumed Dirichlet-Multinomial) with a **prior** that explicitly favors short lists (a truncated-Poisson prior on the number of rules, parameter $\lambda$) and short rules (a truncated-Poisson prior on the number of conditions per rule, parameter $\eta$):

$$p(d|\mathbf{x},\mathbf{y},A,\alpha,\lambda,\eta) \propto p(\mathbf{y}|\mathbf{x},d,\alpha)\cdot p(d|A,\lambda,\eta)$$

Since the best list can't be found in closed form, BRL uses Markov chain Monte Carlo (a Metropolis-Hastings walk): draw an initial random list from the prior, then repeatedly propose small edits (move/add/remove a rule) and accept/reject based on posterior probability, eventually keeping the best-scoring sampled list. **SBRL** (Scalable Bayesian Rule Lists) is the fast variant used for the book's worked examples. On the penguin dataset, SBRL yields a compact 4-rule list (e.g. `if {body_mass_g=[5.1e3,6.3e3]} then p=0.083`, `else if {species=Gentoo} then p=0.873`, ..., `else (default) then p=0.333`) drawn from a pool of pre-mined candidate patterns.

BRL's Bayesian machinery explicitly trades posterior fit against a **[[sparsity|sparsity prior]]** on both list length and rule length — the same interpretability-vs-fit dial that Lasso turns for [[linear-regression]], just expressed as a prior instead of a penalty term. OneR is effectively a one-split [[decision-tree]]; RIPPER's "learn one rule" step is often literally a beam search through a decision-tree path — so all three approaches ultimately lean on tree-like search even though the end product is a flat list of rules rather than a nested tree.

## Strengths

- Arguably the **most interpretable model class** covered in the book, provided rules stay short (roughly ≤3 conditions) and few in number.
- As **expressive as [[decision-tree]]s but more compact** — trees often suffer from replicated sub-trees (identical split structure repeated in a left and right child), which rules avoid.
- **Fast prediction**: only a handful of boolean checks per instance.
- **Robust to monotonic feature transforms and outliers** — only the threshold value in a condition changes, not the rule's meaning or whether it fires.
- Inherently **sparse and selective**: irrelevant features are simply never used in any condition, unlike [[linear-regression]], which assigns a weight to every feature by default.
- Simple rules (e.g. from OneR) make a solid **baseline** for benchmarking more complex models.

## Weaknesses

- Rule-learning research and tooling **skews almost entirely toward classification**; regression requires discretizing the target into intervals first, which loses information, and approaches that only work for one task type are inherently less attractive.
- Continuous **features must also be categorized/binned** to be usable in a condition — a non-trivial, under-specified choice (equal-width intervals? quantiles? how many bins?) that's often just waved away in practice.
- Older rule-learning algorithms are **overfitting-prone**; the three covered here each have at least a partial safeguard — OneR's single-feature scope limits its own flexibility (though it can still overfit high-cardinality features, i.e. a multiple-testing-like problem), RIPPER prunes rules, and BRL's priors regularize both list and rule length.
- Like [[decision-tree]]s, rules can only produce **step functions** — they're bad at representing smooth linear relationships between a feature and the outcome, a direct consequence of needing categorized inputs.

## When to reach for it

When the audience needs something closer to natural language than coefficients or a tree diagram — e.g. regulatory or clinical settings where each decision must be traceable to a short, explicit, auditable condition. [[rulefit]] is the natural upgrade when you want rules' compactness *combined with* a linear model's continuous, additive backbone, rather than committing to a pure list/set of rules.

## Related

- [[rulefit]] — combines rules mined from tree ensembles with a sparse [[linear-regression]] on top; reads this chapter's rules as linear-model features
- [[decision-tree]] — the structural source of many mined rules (root-to-leaf paths)
- [[linear-regression]] — parallel sparsity story: Lasso penalty there vs. Bayesian priors/coverage here
- [[interpretability]] — support = the formal analogue of "explanations are general"
- [[methods-overview]] — by-design branch of the taxonomy
