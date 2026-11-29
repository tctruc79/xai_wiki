---
title: "Tính thưa (Sparsity)"
category: glossary
status: seed
tags: [glossary, simplicity, lasso, explanation-theory]
updated: 2026-07-23
lang: vi
---

# Tính thưa (Sparsity) - <span class="en">Sparsity</span>

Dùng càng ít số hạng khác 0 càng tốt — ít hệ số hoạt động trong một mô hình, ít luật trong một danh sách luật, ít đặc trưng bị thay đổi trong một lời giải thích. Tính thưa là cơ chế lặp đi lặp lại mà qua đó những phần rất khác nhau của cuốn sách cùng theo đuổi một mục tiêu: **ít thứ hơn để con người phải nhớ trong đầu**, chính là điều mà [[interpretability]] gọi là lời giải thích (explanation) "có chọn lọc" (1-3 nguyên nhân, không phải toàn bộ chuỗi nhân quả).<br><span class="en">Using as few non-zero terms as possible — few active coefficients in a model, few rules in a rule list, few changed features in an explanation. Sparsity is the recurring mechanism by which very different parts of the book pursue the same goal: **fewer things for a human to hold in their head**, which is exactly what [[interpretability]] flags as "selected" explanations (1-3 causes, not the full causal chain).</span>

Nơi nó xuất hiện, mỗi nơi với một cơ chế khác nhau:<br><span class="en">Where it shows up, each with a different mechanism:</span>

- **[[linear-regression]]**: hình phạt **Lasso** ($L_1$) đẩy phần lớn các hệ số (coefficient) về đúng bằng 0 — cùng cơ chế mà [[rulefit]] dùng lại để cắt tỉa hàng trăm luật ứng viên xuống thành một danh sách ngắn.<br><span class="en">**[[linear-regression]]**: the **Lasso** ($L_1$) penalty drives most coefficients to exactly zero — the same mechanism [[rulefit]] reuses to prune hundreds of candidate rules down to a short list.</span>
- **[[decision-rules]]**: một *tiên nghiệm* thưa trên độ dài danh sách/luật (Bayesian Rule Lists) đóng vai trò tương tự Lasso, chỉ là trong khung Bayes thay vì khung hợp lý cực đại có hình phạt.<br><span class="en">**[[decision-rules]]**: a sparsity *prior* over list/rule length (Bayesian Rule Lists) plays the same role as Lasso, just in a Bayesian rather than penalized-likelihood framing.</span>
- **[[counterfactual-explanations]]**: tính thưa là một trong các tiêu chí tối ưu hoá tường minh của Wachter et al. — thay đổi càng ít đặc trưng (feature) càng tốt (chuẩn $L_0$ trên phần chênh lệch) để lời giải thích phản thực (counterfactual) đọc như một công thức ngắn gọn, có thể hành động, thay vì một đặc tả lại toàn bộ quan sát (instance).<br><span class="en">**[[counterfactual-explanations]]**: sparsity is one of Wachter et al.'s explicit optimization criteria — change as few features as possible ($L_0$ norm on the diff) so the counterfactual reads like a short, actionable recipe rather than a full re-specification of the instance.</span>
- **[[lime]]**: tính thưa (thông qua một số ít đặc trưng của mô hình thay thế (surrogate)) đánh đổi trực tiếp với [[fidelity]] — LIME không có bảo đảm hình thức nào về sự đánh đổi này, khác với tính đầy đủ theo tiên đề của [[shapley-values]] (xem [[shapley-axioms]]).<br><span class="en">**[[lime]]**: sparsity (via a small number of surrogate-model features) trades off directly against [[fidelity]] — LIME has no formal guarantee on this trade-off, unlike [[shapley-values]]' axiomatic completeness (see [[shapley-axioms]]).</span>

## Liên quan - <span class="en">Related</span>
