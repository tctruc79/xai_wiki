---
title: PDP vs ICE vs ALE (feature effect plots)
category: comparisons
status: fleshed-out
tags: [comparison, global-agnostic, feature-effects, correlation, visualization]
updated: 2026-12-02
---


# PDP vs ICE vs ALE

Sources: Ch. 12, 13, 19, 20 of the book ([raw Ch. 12](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch12), [raw Ch. 13](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch13), [raw Ch. 19](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch19), [raw Ch. 20](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch20))

Three ways to answer "how does the prediction change as feature $x_j$ changes?" They form a family:
[[ceteris-paribus]] varies one feature for one instance; [[individual-conditional-expectation]] (ICE) draws that
curve for every instance; [[partial-dependence-plot]] (PDP) averages the ICE curves; and
[[accumulated-local-effects]] (ALE) replaces the average of predictions with an accumulated average of local
*differences* to survive correlated features.

## At a glance

| | ICE (Ch. 13) | PDP (Ch. 19) | ALE (Ch. 20) |
|---|---|---|---|
| Scope | one curve per instance (local, shown together) | global average | global average |
| What is averaged | nothing — every curve shown | predictions, over the **marginal** distribution of the other features | **differences** in predictions within small intervals, over the **conditional** distribution |
| Correlated features | unrealistic points off the data | biased: averages over impossible combinations | built to handle it |
| Shows heterogeneity / interactions | yes — crossing or fanning curves | no — opposite effects cancel | no (no ICE analogue); 2D ALE shows pure interaction |
| Y-axis | predicted value | predicted value | effect centered at zero (difference from mean prediction) |
| Features per plot | one | one or two | one or two |
| Cost | $n \times$ grid predictions | $n \times$ grid predictions | two predictions per instance (interval edges): $O(n)$, faster |
| Reading | "for this instance, if $x_j$ were $v$…" | "on average, if everyone had $x_j = v$…" | "within this window of $x_j$, predictions change by…" |
| Adds up to the model | no | no (2D PDP includes the 1D effects) | yes: ALE terms form a [[functional-decomposition]] |

## Why the correlation problem decides most cases

The PDP sets $x_j$ to a grid value for *every* instance and keeps the others' values. If $x_j$ is correlated
with other features, many of those rows are impossible — Ch. 19's 2-meter person weighing 50 kg, Ch. 20's
30 m² house with 10 rooms. The model's output on such rows is extrapolation, and the PDP averages it in. ICE
inherits the same issue curve by curve.

An obvious fix — average only over instances whose $x_j$ is near $v$ (the M-plot, Ch. 20) — removes the
impossible rows but mixes in the effect of every correlated feature. ALE takes differences within a narrow
interval for the instances actually in that interval; the correlated features stay roughly fixed inside the
window and cancel out.

## When to use which

The book's rule of thumb (Ch. 20), extended:

| Situation | Use |
|---|---|
| Features roughly independent | PDP, with ICE curves overlaid |
| Suspect heterogeneous effects / interactions | ICE (centered ICE for easier comparison), or PDP split by subgroup |
| Features correlated | ALE; also draw the PDP — if they agree, report the simpler PDP; if they disagree, trust ALE |
| Need to explain one instance | ceteris paribus / one ICE curve |
| Want effects that sum back to the prediction | ALE ([[functional-decomposition]]) |
| Want effect plus spread across instances from one source | SHAP dependence plot ([[shap]]) |

## Shared pitfalls

- **Sparse regions.** All three draw a smooth line through areas with little data; show a rug or histogram of
  $x_j$ and don't read the curve where there is no support.
- **Model ≠ world.** The curves describe the model. Ch. 19 grants PDP a causal reading *for the model*, not for
  the data-generating process.
- **ALE has its own traps**: interval count trades jaggedness against oversmoothing; moving along the curve is
  not "changing one instance"; 2D ALE shows only the extra interaction, not the total effect.
- **Strong correlation remains strong correlation**: even an unbiased ALE can't make "change $x_1$ while holding
  $x_2$ fixed" meaningful if the two always move together.

## Related
- [[ceteris-paribus]]
- [[individual-conditional-expectation]]
- [[partial-dependence-plot]]
- [[accumulated-local-effects]]
- [[functional-decomposition]]
- [[feature-interaction]]
- [[shap]]
- [[feature-importance-methods]]
- [[method-map]]
