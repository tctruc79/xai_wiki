---
title: "Tính thưa (Sparsity)"
category: glossary
chapter: 2, 6, 10, 11, 14, 15
status: fleshed-out
tags: [glossary, simplicity, lasso, explanation-theory]
updated: 2026-12-02
lang: vi
---

# Tính thưa (Sparsity) - <span class="en">Sparsity</span>

Nguồn: Ch. 6, 10, 14, 15 của sách ([raw Ch. 6](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch06), [raw Ch. 10](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch10), [raw Ch. 14](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch14), [raw Ch. 15](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch15))<br><span class="en">Source: Ch. 6, 10, 14, 15 of the book ([raw Ch. 6](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch06), [raw Ch. 10](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch10), [raw Ch. 14](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch14), [raw Ch. 15](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch15))</span>

Dùng càng ít số hạng khác 0 càng tốt — ít hệ số hoạt động trong mô hình, ít luật trong danh sách luật, ít đặc trưng bị thay đổi trong lời giải thích. Những phần rất khác nhau của cuốn sách dùng tính thưa (sparsity) cho cùng một mục đích: **bớt những thứ con người phải giữ trong đầu**. Điều đó nối nó với thuộc tính "được chọn lọc" của lời giải thích tốt trong [[interpretability]] (Ch. 2): con người thích một đến ba nguyên nhân, chứ không phải cả chuỗi nhân quả.<br><span class="en">Using as few non-zero terms as possible — few active coefficients in a model, few rules in a rule list, few changed features in an explanation. Very different parts of the book use it for the same goal: **fewer things for a human to hold in their head**. That links it to the "selected" property of good explanations in [[interpretability]] (Ch. 2): people prefer one to three causes, not the full causal chain.</span>

## Nơi khái niệm xuất hiện và cách đạt được - <span class="en">Where it shows up, and how it is achieved</span>

| Ở đâu<br><span class="en">Where</span> | Cơ chế<br><span class="en">Mechanism</span> |
|---|---|
| [[linear-regression]] (Ch. 6)<br><span class="en">[[linear-regression]] (Ch. 6)</span> | **Lasso** (phạt $L_1$) co các trọng số và đưa nhiều trọng số về đúng 0; chọn biến tiến/lùi là các phương án thay thế<br><span class="en">**Lasso** ($L_1$ penalty) shrinks weights and sets many to exactly zero; forward/backward selection as alternatives</span> |
| [[glm-gam]] (Ch. 8)<br><span class="en">[[glm-gam]] (Ch. 8)</span> | nêu sự thiếu tính thưa (dùng nhiều đặc trưng) là nguồn đầu tiên trong ba nguồn gây mờ đục cho mô hình, bên cạnh tính phi tuyến và tương tác<br><span class="en">names a lack of sparseness (many features used) as the first of three sources of model opacity, next to non-linearity and interactions</span> |
| [[decision-rules]] (Ch. 10)<br><span class="en">[[decision-rules]] (Ch. 10)</span> | "Tính thưa là vua": ít luật hơn và luật ngắn hơn; Bayesian Rule Lists đặt một tiên nghiệm ưu tiên danh sách ngắn với điều kiện ngắn<br><span class="en">"Sparsity is king": fewer and shorter rules; Bayesian Rule Lists put a prior that favors short lists with short conditions</span> |
| [[rulefit]] (Ch. 11)<br><span class="en">[[rulefit]] (Ch. 11)</span> | Lasso tỉa hàng trăm luật ứng viên từ một mô hình tổ hợp cây xuống còn một danh sách ngắn<br><span class="en">Lasso prunes hundreds of candidate rules from a tree ensemble down to a short list</span> |
| [[decision-tree]] (Ch. 9)<br><span class="en">[[decision-tree]] (Ch. 9)</span> | giới hạn độ sâu giữ cho số lá (và số luật) nhỏ<br><span class="en">depth limits keep the number of leaves (and rules) small</span> |
| [[lime]] (Ch. 14)<br><span class="en">[[lime]] (Ch. 14)</span> | người dùng cố định $K$, số đặc trưng trong mô hình thay thế cục bộ<br><span class="en">the user fixes $K$, the number of features in the local surrogate</span> |
| [[counterfactual-explanations]] (Ch. 15)<br><span class="en">[[counterfactual-explanations]] (Ch. 15)</span> | phạt số đặc trưng bị thay đổi, để lời giải thích phản thực đọc như một công thức ngắn<br><span class="en">penalize the number of changed features, so the counterfactual reads like a short recipe</span> |
| [[partial-dependence-plot]] (Ch. 19)<br><span class="en">[[partial-dependence-plot]] (Ch. 19)</span> | một mô hình có ít tương tác hơn và tác động thưa hơn khiến PDP dễ đọc và an toàn hơn<br><span class="en">a model with fewer interactions and sparser effects makes PDPs easier and safer to read</span> |

## Các sự đánh đổi - <span class="en">The trade-offs</span>

- **Tính thưa và hiệu năng.** Với mô hình, ít số hạng hơn thường phải trả giá bằng một phần độ chính xác; Ch. 10 nêu rõ sự đánh đổi này cho các luật.<br><span class="en">**Sparsity vs. performance.** For models, fewer terms usually cost some accuracy; Ch. 10 states the trade-off explicitly for rules.</span>
- **Tính thưa và [[fidelity]].** Với lời giải thích, ít số hạng hơn nghĩa là phép xấp xỉ kém trung thực hơn. LIME để người dùng chọn $K$ — cuốn sách gọi đây là "sự thỏa hiệp giữa độ trung thực và tính thưa" mà người dùng luôn phải đưa ra.<br><span class="en">**Sparsity vs. [[fidelity]].** For explanations, fewer terms mean a less faithful approximation. LIME leaves the choice of $K$ to the user — the book calls this "the compromise between fidelity and sparsity" that the user always has to make.</span>
- **Giá trị Shapley không thưa.** [[shapley-values]] dùng tất cả các đặc trưng, và Ch. 17 gọi chúng là phương pháp sai nếu bạn muốn lời giải thích có chọn lọc, đồng thời gợi ý LIME hoặc [[shap]]. Ở Ch. 18, thêm phạt $L_1$ vào KernelSHAP cho ra lời giải thích thưa, dù Molnar nghi ngờ kết quả có còn là giá trị Shapley hợp lệ không (xem [[shapley-axioms]]).<br><span class="en">**Shapley values are not sparse.** [[shapley-values]] use all the features, and Ch. 17 calls them the wrong method if you want selective explanations, pointing to LIME or to [[shap]]. In Ch. 18, adding an $L_1$ penalty to KernelSHAP gives sparse explanations, though Molnar doubts the result is still a valid Shapley value (see [[shapley-axioms]]).</span>
- **Đặc trưng tương quan.** Lasso có xu hướng giữ lại một đặc trưng trong một nhóm đặc trưng tương quan và loại bỏ phần còn lại, nên trọng số bằng 0 không có nghĩa là đặc trưng bị loại không liên quan đến kết quả.<br><span class="en">**Correlated features.** Lasso tends to keep one of a group of correlated features and drop the rest, so a zero weight doesn't mean the dropped feature is unrelated to the outcome.</span>

## Liên quan - <span class="en">Related</span>

- [[interpretability]]<br><span class="en">[[interpretability]]</span>
- [[fidelity]]<br><span class="en">[[fidelity]]</span>
- [[linear-regression]]<br><span class="en">[[linear-regression]]</span>
- [[decision-rules]]<br><span class="en">[[decision-rules]]</span>
- [[rulefit]]<br><span class="en">[[rulefit]]</span>
- [[lime]]<br><span class="en">[[lime]]</span>
- [[counterfactual-explanations]]<br><span class="en">[[counterfactual-explanations]]</span>
- [[shapley-axioms]]<br><span class="en">[[shapley-axioms]]</span>
