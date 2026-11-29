---
title: RuleFit
category: methods
subcategory: interpretable-model
chapter: 11
status: fleshed-out
tags: [decision-rules, sparse-linear-model, lasso, interaction-effect, feature-importance, winsorizing, gradient-boosting]
updated: 2026-07-23
---


# RuleFit

Source: Ch. 11 of the book ([raw](https://christophm.github.io/interpretable-ml-book/rulefit.html), [original](https://christophm.github.io/interpretable-ml-book/rulefit.html))

## Core idea

RuleFit (Friedman & Popescu 2008) directly fuses the two "by-design" paradigms covered elsewhere in this cluster: it augments [[linear-regression]]'s feature set with automatically-mined [[decision-rules]], then fits a single sparse linear model over both. It exists to solve plain linear regression's single biggest weakness — that interactions must be hand-crafted (see [[glm-gam]]'s manual interaction columns) — without giving up the linear model's additive, coefficient-based style of interpretation.

**Step 1 — rule generation**: train a tree ensemble on the outcome of interest (the original paper and Molnar's examples use gradient boosting, but any tree-ensemble algorithm works — bagged trees, random forest, AdaBoost, MART). Fitting trees to the actual target ensures every split is meaningful for the prediction task, not arbitrary. Then decompose *every path to every node* in *every* tree into a binary rule: chain the split conditions along that path with AND, and discard the node's predicted value — only the conditions survive. A rule takes the general form:

$$r_m(\mathbf{x}) = \prod_{j \in T_m} I(x_j \in s_{jm})$$

where $T_m$ is the set of features used along that path and $I(\cdot)$ is 1 if feature $x_j$ falls in the split-implied subset $s_{jm}$ (an interval for numeric features, a set of categories for categorical ones). Because rules come from *every* node (not just leaves), a 3-terminal-node tree already yields 4 distinct rules, and an ensemble of $M$ trees with $t_m$ terminal nodes each yields $K=\sum_m 2(t_m-1)$ candidate rules in total — routinely hundreds from a modest ensemble. A deliberate trick: trees are grown to *random* depths so the resulting rule pool is diverse in both length and structure. This is exactly the tree-to-rule conversion described in [[decision-tree]] and [[decision-rules]], just applied at ensemble scale to generate a large pool of candidate interaction terms automatically, rather than a single hand-curated rule list.

**Step 2 — sparse linear model**: before fitting, the original ("raw") features are **winsorized** — clipped to a chosen lower/upper quantile ($\delta$, rule of thumb 0.025) to blunt outlier influence — and rescaled to have prior importance comparable to a typical binary rule (multiplied by 0.4, the average standard deviation of a rule with uniformly-distributed support). Combine these processed raw features with all $K$ binary rule features into one design matrix, then fit Lasso:

$$\hat{f}(\mathbf{x}) = \hat{\beta}_0 + \sum_{k=1}^K \hat{\alpha}_k r_k(\mathbf{x}) + \sum_{j=1}^p \hat{\beta}_j l_j(x_j)$$

Lasso's [[sparsity]] penalty (the identical mechanism used in plain [[linear-regression]]) prunes the hundreds of candidate rules down to a small handful with non-zero weight — Molnar's bike-rental example generates 368 candidate rules from 8 original features, of which only 33 survive Lasso with non-zero weight.

## Interpretation

Because the end product is a linear model, interpretation is identical to [[linear-regression]]/[[logistic-regression]]: a rule's weight $\alpha_k$ is the outcome change when its condition is satisfied (all else fixed) — exactly like a coefficient, except the "feature" is now a binary AND-of-conditions rather than a raw column. Raw-feature weights $\beta_j$ keep their usual linear-regression reading. For classification (logistic RuleFit), a rule firing multiplies the odds by $\exp(\alpha_k)$, mirroring [[logistic-regression]]'s odds-ratio interpretation exactly.

> *Interpretation template*: "If all conditions of rule $r_k$ apply, the predicted outcome changes by $\alpha_k$, given all other features/rules remain fixed."

### Worked example: bike rentals

Fitting RuleFit on the bike-rental data yields rules like:

| Rule | Weight | Importance |
|---|---|---|
| temp > 12 & hum <= 86 | 626 | 311 |
| cnt_2d_bfr > 5382 & hum <= 80 | 661 | 299 |
| cnt_2d_bfr > 2703 & weather in ("GOOD") | 426 | 213 |
| cnt_2d_bfr > 5047 & temp > 9 | 376 | 178 |
| 4 <= windspeed <= 24 | -32 | 161 |

Reading the top rule: if `temp > 12` and `hum <= 86` both hold, predicted rentals increase by 626, all else fixed. Aggregating importance across both raw terms and every rule a feature appears in shows temperature, humidity, and the recent-count feature (`cnt_2d_bfr`) as the globally most important predictors.

**Feature importance formula**: for a raw linear term, importance is $I_j = |\hat\beta_j|\cdot\text{std}(l_j(x_j))$ (weight scaled by how much that feature actually varies in the data). For a rule, importance is $I_k = |\hat\alpha_k|\cdot\sqrt{s_k(1-s_k)}$, where $s_k$ is the rule's **support** — the fraction of instances for which it fires, $s_k = \frac1n\sum_i r_k(\mathbf{x}^{(i)})$ — echoing the same support concept used throughout [[decision-rules]]. Because a raw feature can appear both as a linear term and inside many rules, its *total* per-instance importance sums the linear-term importance and a share of every rule's importance it participates in (divided by that rule's number of conditions, $m_k$, to avoid double-counting): $J_j(x_j) = I_j(x_j) + \sum_{k\mid x_j\in r_k} I_k(r_k)/m_k$. Summing across all instances gives the global feature importance shown above. This bespoke importance measure is RuleFit's one deviation from "just reuse other chapters' diagnostics" — everything else it recommends ([[permutation-feature-importance]], [[partial-dependence-plot]], [[feature-interaction]]) is explicitly model-agnostic tooling borrowed as-is.

The "holding all else fixed" caveat inherited from linear regression gets genuinely awkward here because rules can **overlap**: e.g. `temp > 10` and `temp > 15 & weather=GOOD` — whenever the second rule fires, the first necessarily fires too (temp > 15 implies temp > 10). Reading the second rule's weight in isolation ("assuming all else fixed, good weather above 15 degrees increases predicted rentals by $\alpha_2$") is not really coherent, since triggering it mechanically triggers the first rule as well — you can't actually hold "all else" fixed while flipping just one of two logically entangled binary features.

## Strengths

- Automatically adds **interaction effects** to a linear model — no manual specification, unlike [[glm-gam]]'s interaction columns.
- Handles both **regression and classification** tasks.
- Individual rules are **easy to read**: binary, and (if kept short — one to three conditions, i.e. tree depth ≤ 3) genuinely interpretable.
- Because most rules have zero weight for any given instance, **local interpretability is good too** — only a handful of rules actually fire per prediction, even though the global rule pool is huge.
- Comes with (and explicitly recommends) a set of **model-agnostic diagnostic tools** — [[permutation-feature-importance]], [[partial-dependence-plot]], [[feature-interaction]] — rather than reinventing them.

## Weaknesses

- Interpretability **degrades as the number of non-zero rules grows**; forcing feature effects to be monotonic is one mitigation the book mentions.
- **Anecdotally weaker real-world predictive performance** than the tree ensembles it's derived from, despite the original paper's claims of near-random-forest accuracy — Molnar reports disappointing results in his own trials and suggests trying it on your own problem rather than trusting the paper's numbers.
- The linear-model **"ceteris paribus" interpretation becomes genuinely misleading under overlapping rules**, as detailed above — a structural problem, not just a minor caveat, since any two rules that share a condition or imply one another break the "holding everything else fixed" fiction.

## Comparison: RuleFit vs. plain decision rules vs. plain linear models

RuleFit is explicitly positioned as a hybrid that inherits strengths from — and patches specific weaknesses of — both sibling families:

- Against **[[decision-rules]]**: a lone rule list/set is either purely categorical-feature-friendly (rules need binned inputs) or misses smooth, linear trends entirely — Molnar's own RIPPER example on the bike data shows rules struggling to represent the genuinely linear relationship between `cnt` and `cnt_2d_bfr`. RuleFit sidesteps this by keeping the *original* continuous features as linear terms alongside the mined rules, precisely so linear trends aren't forced through a step function.
- Against **[[linear-regression]]** (and its extensions in [[glm-gam]]): a plain linear model cannot detect interactions on its own; you must hand-specify every interaction column. RuleFit's rules are exactly the automatically-discovered interaction terms a GLM/GAM would otherwise need built by hand.
- The trade RuleFit makes for this hybrid power: it inherits linear regression's least intuitive property (the "all else fixed" ceteris paribus reading) and makes it *worse*, not better, since mined rules routinely overlap and imply one another in ways that raw, independently-measured input features usually don't.

Related but distinct alternatives the book flags: **skope-rules** (Python; also extracts rules from tree ensembles, but selects final rules via recall/precision/F1 thresholds and a diversity criterion instead of Lasso), and **model-based boosting** (mboost, R package) — which similarly mixes linear and rule/tree components but via a boosting procedure rather than Lasso-regularized rule mining.

## When to reach for it

The natural choice when you want [[linear-regression]]'s coefficient-based interpretability *and* automatically-discovered feature interactions, without hand-building interaction terms ([[glm-gam]]) or giving up on linearity entirely for a full tree ensemble.

## Related

- [[decision-rules]] — RuleFit's rules are exactly this chapter's rule format, just machine-mined at scale
- [[linear-regression]] — the sparse linear backbone (Lasso) RuleFit fits over rules + raw features
- [[decision-tree]] — the source structure (root-to-leaf paths) that generates candidate rules
- [[glm-gam]] — the manual-interaction alternative RuleFit's automatic mining replaces
- [[permutation-feature-importance]] / [[partial-dependence-plot]] / [[feature-interaction]] — the model-agnostic diagnostics RuleFit explicitly reuses rather than reinventing
- [[sparsity]] — the Lasso mechanism that prunes hundreds of candidate rules to a handful
- [[methods-overview]] — by-design branch of the taxonomy; RuleFit is the cluster's clearest hybrid case
