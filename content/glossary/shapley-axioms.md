---
title: "Các tiên đề Shapley"
category: glossary
status: seed
tags: [glossary, game-theory, feature-attribution]
updated: 2026-07-23
lang: vi
---

# Các tiên đề Shapley - <span class="en">Shapley Axioms</span>

Bốn tính chất lý thuyết trò chơi xác định duy nhất giá trị Shapley (Shapley value) là cách công bằng *duy nhất* để chia tổng giá trị của một dự đoán (prediction) cho các đặc trưng (feature) (ban đầu là: chia phần chi trả (payout) của một trò chơi cho các người chơi). Được giới thiệu trong [[shapley-values]] (Ch. 17):<br><span class="en">The four game-theoretic properties that uniquely pin down the Shapley value as *the* fair way to split a prediction's total value among features (originally: split a game's payout among players). Introduced in [[shapley-values]] (Ch. 17):</span>

- **Tính hiệu quả (Efficiency)**: tổng đóng góp của từng đặc trưng bằng đúng khoảng chênh giữa dự đoán và dự đoán trung bình — không thừa gì, không đếm trùng gì.<br><span class="en">**Efficiency**: the per-feature contributions sum exactly to the gap between the prediction and the average prediction — nothing left over, nothing double-counted.</span>
- **Tính đối xứng (Symmetry)**: hai đặc trưng đóng góp như nhau cho mọi liên minh (coalition) khả dĩ sẽ nhận giá trị như nhau.<br><span class="en">**Symmetry**: two features that contribute identically to every possible coalition get identical values.</span>
- **Tính giả (Dummy)**: một đặc trưng không bao giờ làm thay đổi dự đoán, trong bất kỳ liên minh nào, sẽ nhận giá trị đúng bằng 0.<br><span class="en">**Dummy**: a feature that never changes the prediction, in any coalition, gets a value of exactly 0.</span>
- **Tính cộng tính (Additivity)**: các giá trị kết hợp gọn gàng qua các mô hình kết hợp (ví dụ: lấy trung bình giá trị Shapley của từng cây trong một rừng ngẫu nhiên (random forest) để có giá trị của cả rừng).<br><span class="en">**Additivity**: values combine cleanly across ensembled models (e.g., average a random forest's per-tree Shapley values to get the forest's).</span>

Nền tảng tiên đề này chính là điều *cốt lõi* phân biệt [[shapley-values]] / [[shap]] với các phương pháp phân bổ cộng tính khác:<br><span class="en">This axiomatic grounding is *the* thing that distinguishes [[shapley-values]] / [[shap]] from other additive attribution methods:</span>

- **[[shap]]** đổi tên Tính hiệu quả thành "độ chính xác cục bộ" (local accuracy) và bổ sung một cách tường minh hai yêu cầu nữa (Tính khuyết thiếu (Missingness), Tính nhất quán (Consistency)) bên cạnh bốn tiên đề.<br><span class="en">**[[shap]]** renames Efficiency "local accuracy" and explicitly adds two more desiderata (Missingness, Consistency) on top of the four axioms.</span>
- **[[lime]]** tạo ra những con số theo từng đặc trưng trông bề ngoài tương tự (trọng số của một mô hình thay thế (surrogate) tuyến tính cục bộ) nhưng *không* mang bảo đảm nào như vậy — các phân bổ của LIME không được chứng minh là có tổng bằng bất cứ thứ gì, không đối xử đối xứng với các đặc trưng đối xứng, và có thể gán trọng số khác 0 cho một đặc trưng thực sự không liên quan. Đây là sự tương phản lý thuyết quan trọng nhất giữa hai họ phương pháp giải thích cục bộ.<br><span class="en">**[[lime]]** produces superficially similar per-feature numbers (weights of a local linear surrogate) but carries *no* such guarantee — LIME's attributions don't provably sum to anything, don't treat symmetric features symmetrically, and can assign non-zero weight to a truly irrelevant feature. This is the single most important theoretical contrast between the two local-explanation families.</span>
- Một số phương pháp phân bổ cho mạng nơ-ron (ví dụ Integrated Gradients, được nhắc đến trong [[saliency-maps]]) được thiết kế một cách tường minh để "đầy đủ" theo đúng nghĩa của Tính hiệu quả — tổng các phân bổ bằng đúng khoảng chênh của dự đoán — cho thấy ảnh hưởng của các tiên đề vượt ra ngoài phạm vi các phương pháp lý thuyết trò chơi thuần tuý.<br><span class="en">Some neural-network attribution methods (e.g. Integrated Gradients, mentioned in [[saliency-maps]]) are explicitly designed to be "complete" in the same Efficiency sense — attributions sum exactly to the prediction gap — showing the axioms' influence outside of game-theoretic methods proper.</span>

## Liên quan - <span class="en">Related</span>
