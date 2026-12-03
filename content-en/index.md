---
title: "xAI Wiki — Interpretable Machine Learning"
aliases: ["overview"]
---


Catalog of every page in `wiki/`. Updated on every ingest and every filed query.
See CLAUDE.md for conventions, log.md for the timeline.

**Coverage: 34 / 34 content chapters ingested** (Ch. 1-34), plus Appendix A & B (glossary). Skipped by design:
Ch. 35 Translations, Ch. 36 Citing this Book, Ch. 37 Acknowledgments (metadata, no content), and
Appendix C (R packages) / D (References) (tooling/bibliography, not conceptual) — see CLAUDE.md §2.

**Depth: all 34 chapter pages are `status: fleshed-out`** (deepened 2026-07-23 — full mechanics, worked
examples, and complete strengths/weaknesses lists, not just headline summaries; ~58,000 words total across
`wiki/`, vs. ~102,000 words in the underlying `raw/book/` source — roughly 57% retained after the deepen
pass, up from ~22% at initial ingest). The 10 glossary pages were fleshed out on 2026-12-02 (definition,
where the term appears across chapters, cross-links), and 4 comparison pages were added; ~65,600 words
across `wiki/` now. No page is `status: seed`.

---

## Concepts
_Framing/theory chapters — what interpretability is, why it matters, how to evaluate it._

- [[introduction|Introduction]] — Clever Hans as the reason performance ≠ interpretability; sets up the book's (and this wiki's) concepts/methods split. *(Ch. 1)*
- [[interpretability|Interpretability]] — defines interpretability vs. explainability; seven drivers of why it matters (incl. debugging/auditing); seven properties of a human-friendly explanation. *(Ch. 2)*
- [[goals-of-interpretability|Goals of Interpretability]] — the three goals (improve/justify/discover) as a filter for picking a method. *(Ch. 3)*
- [[methods-overview|Methods Overview]] — by-design vs. post-hoc vs. model-agnostic (local/global) taxonomy; SIPA principle; Rashomon effect. *(Ch. 4)*
- [[data-and-models|Data and Models]] — running examples (bike rental, penguins); correlation-check-before-interpreting; Simpson's paradox. *(Ch. 5)*
- [[evaluation|Evaluation of Interpretability Methods]] — three evaluation levels (application/human/function); ties back to Ch. 2's explanation properties. *(Ch. 32)*
- [[story-time|Story Time]] — fictional vignettes dramatizing safety/debugging, recourse/justification, and misspecification themes. *(Ch. 33)*
- [[future-of-interpretability|The Future of Interpretability]] — predictions: model-agnostic dominance, automated interpretability. *(Ch. 34)*

## Methods

### Interpretable Models (Ch. 6–11)
- [[linear-regression|Linear Regression]] — weighted-sum model; coefficient interpretation, R², Lasso sparsity, assumptions. *(Ch. 6)*
- [[logistic-regression|Logistic Regression]] — sigmoid-link extension for classification; log-odds/odds-ratio interpretation. *(Ch. 7)*
- [[glm-gam|GLM, GAM and more]] — three fixes to linear-model assumptions: link functions, interactions, GAM splines. *(Ch. 8)*
- [[decision-tree|Decision Tree]] — CART recursive partitioning; path-based interpretation, Gini importance bias, instability. *(Ch. 9)*
- [[decision-rules|Decision Rules]] — IF-THEN rules (OneR, RIPPER, Bayesian Rule Lists); support/accuracy, lists vs. sets. *(Ch. 10)*
- [[rulefit|RuleFit]] — fuses tree-mined decision rules with sparse linear/Lasso fitting. *(Ch. 11)*

### Local Model-Agnostic Methods (Ch. 12–18)
- [[ceteris-paribus|Ceteris Paribus Plots]] — one-feature sensitivity curve for a single instance; building block for ICE. *(Ch. 12)*
- [[individual-conditional-expectation|Individual Conditional Expectation (ICE)]] — overlaid CP curves; reveals heterogeneity a PDP average hides. *(Ch. 13)*
- [[lime|LIME]] — local weighted-regression surrogate; fidelity/sparsity trade-off, no fairness guarantee. *(Ch. 14)*
- [[counterfactual-explanations|Counterfactual Explanations]] — minimal feature change that flips a prediction; direct application of contrastive explanation. *(Ch. 15)*
- [[anchors|Scoped Rules (Anchors)]] — IF-THEN rule with precision/coverage guarantee via bandit+beam search. *(Ch. 16)*
- [[shapley-values|Shapley Values]] — game-theoretic fair attribution; contrastive-vs-average-baseline. *(Ch. 17)*
- [[shap|SHAP]] — Shapley values' estimation/presentation layer (KernelSHAP, TreeSHAP); the LIME↔Shapley bridge. *(Ch. 18)*

### Global Model-Agnostic Methods (Ch. 19–26)
- [[partial-dependence-plot|Partial Dependence Plot (PDP)]] — average effect via marginal-distribution averaging; breaks under correlation. *(Ch. 19)*
- [[accumulated-local-effects|Accumulated Local Effects (ALE)]] — correlation-robust fix for PDP via conditional-distribution differencing. *(Ch. 20)*
- [[feature-interaction|Feature Interaction]] — Friedman's H-statistic: variance-share measure of interaction strength. *(Ch. 21)*
- [[functional-decomposition|Functional Decomposition]] — theoretical umbrella unifying PDP/ALE/H-statistic. *(Ch. 22)*
- [[permutation-feature-importance|Permutation Feature Importance]] — importance via error increase after shuffling a feature. *(Ch. 23)*
- [[lofo-importance|Leave One Feature Out (LOFO) Importance]] — importance via retraining without the feature; contrasted with PFI. *(Ch. 24)*
- [[surrogate-models|Surrogate Models]] — fit an interpretable model to a black box's predictions; explicit fidelity/simplicity trade-off. *(Ch. 25)*
- [[prototypes-and-criticisms|Prototypes and Criticisms]] — MMD-critic: representative + poorly-represented instances. *(Ch. 26)*

### Neural Network Interpretation (Ch. 27–31)
- [[learned-features|Learned Features]] — Feature Visualization + Network Dissection; neuron→pixel→concept ladder. *(Ch. 27)*
- [[saliency-maps|Saliency Maps]] — pixel attribution taxonomy; well-documented fidelity/sanity-check failures. *(Ch. 28)*
- [[detecting-concepts|Detecting Concepts]] — TCAV mechanics; ACE, Concept Bottleneck Models, Concept Whitening. *(Ch. 29)*
- [[adversarial-examples|Adversarial Examples]] — FGSM, one-pixel, adversarial patch; attack/defense framing, robustness. *(Ch. 30)*
- [[influential-instances|Influential Instances]] — deletion diagnostics vs. influence functions; training-data-centric explanation. *(Ch. 31)*

## Glossary
- [[fidelity|Fidelity]] — how truthfully an explanation reflects actual model behavior; humans weight it below selectivity/contrast/social fit. *(from Ch. 2 — linked from 16 pages)*
- [[black-box|Black Box Model]] — a model whose internals can't be read directly; the assumption underlying every model-agnostic method. *(promoted from Appendix A — linked from 7 pages)*
- [[sparsity|Sparsity]] — using as few non-zero terms as possible; the same goal pursued by Lasso, rule-list priors, and counterfactual minimality via different mechanisms. *(promoted — linked from 10 pages)*
- [[shapley-axioms|Shapley Axioms]] — Efficiency/Symmetry/Dummy/Additivity, the four properties that make Shapley values the unique "fair" attribution. *(promoted — linked from 8 pages)*
- [[rashomon-effect|Rashomon Effect]] — equally-good models can disagree on which features matter; a structural limit on interpretability itself. *(promoted — linked from 5 pages)*
- [[stakeholder|Stakeholder]] — different audiences (creator, operator, decision subject, auditor...) want different explanations from the same model. *(promoted — linked from 6 pages)*
- [[recourse|Recourse]] — an actionable path to a different outcome, not just an explanation of the current one; the decision subject's specific stakeholder need. *(promoted — linked from 8 pages)*
- [[coalition|Coalition]] — a subset of features treated as "present" (game-theory vocabulary); the shared foundation Shapley Values and SHAP are both built on. *(promoted during the deepen pass — linked from 5 pages)*
- [[ml-terms|Machine Learning Terms]] — baseline ML vocabulary (algorithm, model, dataset, instance, feature, task). *(Appendix A)*
- [[math-terms|Math Terms]] — notation key for the book's recurring symbols. *(Appendix B)*

## Comparisons
_Query-derived, cross-method comparison pages — filed here as you ask questions that are worth keeping._

- [[lime-vs-shap|LIME vs SHAP]] — same additive form, different guarantees: weighting rule, axioms, stability, when to use which. *(Ch. 14, 17, 18)*
- [[pdp-ice-ale|PDP vs ICE vs ALE]] — feature-effect plots compared: what each averages, how they handle correlated features, the book's PDP-or-ALE rule of thumb. *(Ch. 12, 13, 19, 20)*
- [[feature-importance-methods|Feature Importance Methods]] — PFI vs LOFO vs SHAP importance: three definitions of "important", marginal vs conditional, pitfalls. *(Ch. 18, 19, 23, 24)*
- [[counterfactuals-vs-anchors|Counterfactuals vs Anchors]] — minimal change that flips a prediction vs sufficient rule that keeps it, with LIME as the third local option. *(Ch. 14, 15, 16)*

## Synthesis
_Big-picture pages: book overview, method map, evolving thesis._

- [[method-map|Method Map]] — all 26 methods (Ch. 6–31) on one set of axes: master table, lineage diagram, question→method lookup, shared failure modes, output shapes. *(synthesis of Ch. 3, 4, 6–31)*
- [[about-the-book|About the Book]] — scope, structure, audience, and what's new in the 3rd edition (LOFO, Ceteris Paribus, two new intro chapters, penguins dataset). *(Ch. 0)*

---

## Glossary term candidates (flagged during ingest/deepen passes, not yet split into pages)

Surfaced across the 2026-07-23 ingest and deepen passes as terms that recur across multiple pages and might
deserve their own glossary entry later (the way [[fidelity]], [[black-box]], [[sparsity]], [[shapley-axioms]],
[[rashomon-effect]], [[stakeholder]], [[recourse]], and [[coalition]] already were — those 8 cleared the
promotion bar of "referenced across 3+ pages, not already the dedicated subject of one of them"). Each
remaining term below either lives in only 1-2 pages, or *is* the dedicated subject of the one page that uses
it heavily (e.g. H-statistic is [[feature-interaction]] itself) — so it wasn't split out separately:

*Explanation theory*: SIPA principle, misspecification, Clever Hans predictor, Simpson's paradox.

*Local/global method theory*: local fidelity (see [[fidelity]] instead — same concept, not distinct enough to split), coverage/precision (anchors), multi-armed bandit, marginal vs. conditional distribution, functional ANOVA (subject of [[functional-decomposition]]), maximum mean discrepancy / MMD (subject of [[prototypes-and-criticisms]]), witness function, antithetic sampling.

*Interpretable models*: additive model, odds ratio / log-odds, link function (subject of [[glm-gam]]), support (covered inline in [[decision-rules]]/[[rulefit]]).

*Neural network methods*: activation maximization, network dissection, sanity checks — subject of [[saliency-maps]], concept activation vector / TCAV (subject of [[detecting-concepts]]), influence function (subject of [[influential-instances]]), Cook's distance / DFBETA, fast gradient sign method, disentanglement.
