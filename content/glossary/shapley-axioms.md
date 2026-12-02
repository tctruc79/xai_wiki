---
title: "Các tiên đề Shapley"
category: glossary
chapter: 17, 18
status: fleshed-out
tags: [glossary, game-theory, feature-attribution]
updated: 2026-12-02
lang: vi
---

# Các tiên đề Shapley - <span class="en">Shapley Axioms</span>

Nguồn: Ch. 17 và 18 của sách ([raw Ch. 17](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch17), [raw Ch. 18](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch18))<br><span class="en">Source: Ch. 17 and 18 of the book ([raw Ch. 17](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch17), [raw Ch. 18](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch18))</span>

Bốn thuộc tính cùng nhau định nghĩa một "cách chia phần chi trả công bằng" trong lý thuyết trò chơi hợp tác. Giá trị Shapley là phương pháp phân bổ **duy nhất** thỏa mãn cả bốn, và đó là lý do cuốn sách gọi nó là phương pháp giải thích duy nhất có nền tảng lý thuyết vững chắc. Được giới thiệu trong [[shapley-values]] (Ch. 17); "trò chơi" = dự đoán của mô hình cho một quan sát, "người chơi" = các giá trị đặc trưng của quan sát, "phần chi trả" = dự đoán trừ đi dự đoán trung bình.<br><span class="en">The four properties that together define a "fair payout" in cooperative game theory. The Shapley value is the **only** attribution method that satisfies all four, which is why the book calls it the only explanation method with a solid theory. Introduced in [[shapley-values]] (Ch. 17); "game" = the model's prediction for one instance, "players" = the instance's feature values, "payout" = prediction minus average prediction.</span>

## Bốn tiên đề - <span class="en">The four axioms</span>

| Tiên đề<br><span class="en">Axiom</span> | Phát biểu<br><span class="en">Statement</span> | Điều nó mang lại<br><span class="en">What it buys you</span> |
|---|---|---|
| **Hiệu quả (Efficiency)**<br><span class="en">**Efficiency**</span> | tổng đóng góp của mọi đặc trưng bằng $\hat{f}(\mathbf{x}) - \mathbb{E}[\hat{f}(X)]$<br><span class="en">the contributions of all features sum to $\hat{f}(\mathbf{x}) - \mathbb{E}[\hat{f}(X)]$</span> | khoảng chênh lệch dự đoán được phân bổ hết; không thừa, không tính trùng<br><span class="en">the prediction gap is fully distributed; nothing left over or double-counted</span> |
| **Đối xứng (Symmetry)**<br><span class="en">**Symmetry**</span> | nếu các đặc trưng $j$ và $k$ đóng góp như nhau vào mọi [[coalition]], chúng nhận cùng một giá trị Shapley<br><span class="en">if features $j$ and $k$ add the same value to every [[coalition]], they get the same Shapley value</span> | không thiên vị tùy tiện giữa các đặc trưng có thể hoán đổi cho nhau<br><span class="en">no arbitrary favoritism between interchangeable features</span> |
| **Giả (Dummy)**<br><span class="en">**Dummy**</span> | một đặc trưng không bao giờ làm thay đổi dự đoán, trong bất kỳ liên minh nào, nhận giá trị 0<br><span class="en">a feature that never changes the prediction, in any coalition, gets 0</span> | đặc trưng không liên quan không được ghi công<br><span class="en">irrelevant features are not credited</span> |
| **Cộng tính (Additivity)**<br><span class="en">**Additivity**</span> | với một trò chơi kết hợp $val + val^+$, các giá trị Shapley cộng lại: $\phi_j + \phi_j^+$<br><span class="en">for a combined game $val + val^+$, the Shapley values add: $\phi_j + \phi_j^+$</span> | mô hình tổ hợp phân rã được: tính theo từng cây, rồi lấy trung bình cho rừng ngẫu nhiên<br><span class="en">ensembles decompose: compute per tree, then average for a random forest</span> |

Cộng tính là tiên đề có tác dụng thực tiễn lớn nhất: nó cho phép TreeSHAP tính giá trị theo từng cây và kết hợp chúng theo đúng cách mô hình tổ hợp kết hợp các dự đoán ([[shap]]).<br><span class="en">Additivity is the one with the most practical punch: it is what lets TreeSHAP compute values tree by tree and combine them the way the ensemble combines predictions ([[shap]]).</span>

## Phiên bản các thuộc tính của SHAP - <span class="en">SHAP's version of the properties</span>

Lundberg & Lee (2017) phát biểu ba thuộc tính cho phân bổ đặc trưng cộng tính, mà cuốn sách ánh xạ ngược về bốn tiên đề ở Ch. 18:<br><span class="en">Lundberg & Lee (2017) state three properties for additive feature attribution, which the book maps back to the four axioms in Ch. 18:</span>

- **Độ chính xác cục bộ (Local accuracy)** — chính là tiên đề Hiệu quả dưới tên khác, viết bằng vector liên minh: với $\phi_0 = \mathbb{E}[\hat{f}(X)]$ và mọi $z_j' = 1$, tổng các giá trị phân bổ bằng dự đoán.<br><span class="en">**Local accuracy** — Efficiency under another name, written with the coalition vector: with $\phi_0 = \mathbb{E}[\hat{f}(X)]$ and all $z_j' = 1$, the attributions sum to the prediction.</span>
- **Tính vắng mặt (Missingness)** — một đặc trưng vắng mặt khỏi liên minh ($z_j' = 0$) nhận giá trị phân bổ 0. Đây không phải tiên đề Shapley; nó chỉ có ý nghĩa với các đặc trưng hằng/bị thiếu trong đầu vào đơn giản hóa.<br><span class="en">**Missingness** — a feature that is absent from the coalition ($z_j' = 0$) gets attribution 0. Not a Shapley axiom; it only matters for features that are constant/missing in the simplified input.</span>
- **Tính nhất quán (Consistency)** — nếu mô hình thay đổi sao cho đóng góp biên của một đặc trưng tăng hoặc giữ nguyên trong mọi liên minh, thì giá trị phân bổ của nó không được giảm. Tuyến tính (Cộng tính), Giả và Đối xứng suy ra được từ thuộc tính này.<br><span class="en">**Consistency** — if the model changes so that a feature's marginal contribution grows or stays the same in every coalition, its attribution must not decrease. Linearity (Additivity), Dummy and Symmetry follow from it.</span>

## Những gì các tiên đề *không* bảo đảm - <span class="en">What the axioms do *not* guarantee</span>

- Chúng định nghĩa một cách chia công bằng **dự đoán so với một bộ dữ liệu tham chiếu**, không phải tác động lên kết quả ngoài đời thực, và cũng không phải "dự đoán nếu bỏ đặc trưng đi" (các cách hiểu sai phổ biến được liệt kê trong [[shapley-values]]).<br><span class="en">They define a fair split of **the prediction relative to a reference dataset**, not an effect on the outcome in the world, and not "the prediction if the feature were removed" (common misreadings listed in [[shapley-values]]).</span>
- Chúng không nói gì về việc dùng **hàm giá trị** (value function) nào. Lấy mẫu theo phân phối biên và theo phân phối có điều kiện cho các đặc trưng vắng mặt đều thỏa mãn cùng các tiên đề nhưng cho ra các con số khác nhau; TreeSHAP phụ thuộc đường đi (path-dependent) có thể gán giá trị khác 0 cho những đặc trưng mô hình không dùng khi chúng tương quan với các đặc trưng được dùng ([[shap]]).<br><span class="en">They say nothing about which **value function** is used. Marginal and conditional sampling of absent features satisfy the same axioms yet give different numbers; path-dependent TreeSHAP can give non-zero values to features the model doesn't use when they are correlated with ones it does ([[shap]]).</span>
- Chúng không tạo ra [[sparsity]]: mọi đặc trưng đều nhận một giá trị.<br><span class="en">They don't produce [[sparsity]]: every feature gets a value.</span>

## Đối chiếu với các phương pháp phân bổ khác - <span class="en">Contrast with other attribution methods</span>

- **[[lime]]** có cùng dạng đầu ra cộng tính nhưng không có bảo đảm nào trong số này: các trọng số của nó không nhất thiết cộng lại bằng khoảng chênh lệch dự đoán, và không có gì ràng buộc các đặc trưng đối xứng phải được đối xử như nhau. Nhận định của cuốn sách ở Ch. 17: LIME giả định mô hình hành xử tuyến tính quanh quan sát, mà không có lý thuyết nào giải thích vì sao điều đó đúng. Xem [[lime-vs-shap]].<br><span class="en">**[[lime]]** has the same additive output form but none of these guarantees: its weights need not sum to the prediction gap, and nothing ties symmetric features together. The book's verdict in Ch. 17: LIME assumes the model behaves linearly near the instance, with no theory for why that should hold. See [[lime-vs-shap]].</span>
- **Các phương pháp phân bổ theo đường đi (path-attribution)** trong [[saliency-maps]] (Ch. 28) so sánh một ảnh với một ảnh mốc (ví dụ ảnh toàn màu xám) và chia phần chênh lệch giữa dự đoán thực và dự đoán mốc cho các điểm ảnh — ý tưởng Hiệu quả được mang sang mạng nơ-ron, với ảnh mốc thay cho bộ dữ liệu tham chiếu. Cuốn sách gọi các phương pháp này là "đầy đủ" (complete) khi tổng điểm liên quan bằng đúng phần chênh lệch đó; Integrated Gradients và SHAP là các ví dụ được nêu.<br><span class="en">**Path-attribution methods** in [[saliency-maps]] (Ch. 28) compare an image to a baseline (e.g. an all-gray image) and divide the difference between actual and baseline prediction among the pixels — the Efficiency idea carried over to neural networks, with a baseline image in place of the reference dataset. The book calls such methods "complete" when the relevance scores sum exactly to that difference; Integrated Gradients and SHAP are its examples.</span>

## Liên quan - <span class="en">Related</span>

- [[shapley-values]]<br><span class="en">[[shapley-values]]</span>
- [[shap]]<br><span class="en">[[shap]]</span>
- [[coalition]]<br><span class="en">[[coalition]]</span>
- [[lime]]<br><span class="en">[[lime]]</span>
- [[saliency-maps]]<br><span class="en">[[saliency-maps]]</span>
- [[lime-vs-shap]]<br><span class="en">[[lime-vs-shap]]</span>
- [[feature-importance-methods]]<br><span class="en">[[feature-importance-methods]]</span>
