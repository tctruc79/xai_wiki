---
title: "Liên minh (Coalition)"
category: glossary
chapter: 17, 18
status: fleshed-out
tags: [glossary, game-theory, feature-attribution]
updated: 2026-12-02
lang: vi
---

# Liên minh (Coalition) - <span class="en">Coalition</span>

Nguồn: Ch. 17 và 18 của sách ([raw Ch. 17](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch17), [raw Ch. 18](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch18))<br><span class="en">Source: Ch. 17 and 18 of the book ([raw Ch. 17](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch17), [raw Ch. 18](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch18))</span>

Từ vựng lý thuyết trò chơi được vay mượn trực tiếp vào lĩnh vực phân bổ đặc trưng (feature attribution): một **liên minh** là bất kỳ tập con nào của các đặc trưng (trong bối cảnh lý thuyết trò chơi gốc là bất kỳ tập con nào của các *người chơi* (player)) được coi là "có mặt", còn mọi đặc trưng nằm ngoài tập con được coi là "vắng mặt". Với $M$ đặc trưng có $2^M$ liên minh khả dĩ, từ tập rỗng (không đặc trưng nào có mặt) đến tập đầy đủ (mọi đặc trưng đều có mặt).<br><span class="en">Game-theory vocabulary borrowed directly into feature attribution: a **coalition** is any subset of the features (in the original game-theoretic setting, any subset of *players*) treated as "present," with every feature outside the subset treated as "absent." For $M$ features there are $2^M$ possible coalitions, from the empty set (no features present) to the full set (all features present).</span>

## Cách cuốn sách sử dụng khái niệm - <span class="en">How the book uses it</span>

Cách đặt vấn đề ở Ch. 17: mỗi giá trị đặc trưng của quan sát là một người chơi, dự đoán là phần chi trả, và câu hỏi là chia phần chi trả sao cho công bằng. **Đóng góp biên** (marginal contribution) của một đặc trưng vào một liên minh là mức thay đổi của dự đoán khi đặc trưng đó gia nhập liên minh. Giá trị Shapley của đặc trưng là trung bình có trọng số các đóng góp biên của nó trên *mọi* liên minh của các đặc trưng còn lại — chứ không chỉ một liên minh. Ví dụ căn hộ làm điều này trở nên cụ thể: để định giá `cat-banned`, cuốn sách liệt kê cả 8 liên minh của ba giá trị đặc trưng còn lại (`{}`, `{park-nearby}`, `{area-50}`, …, `{park-nearby, area-50, floor-2nd}`) và tính dự đoán khi có và không có `cat-banned` được thêm vào mỗi liên minh.<br><span class="en">The Ch. 17 framing: each feature value of the instance is a player, the prediction is the payout, and the question is how to split the payout fairly. A feature's **marginal contribution** to one coalition is the change in prediction when that feature joins it. The Shapley value of the feature is the weighted average of its marginal contributions over *every* coalition of the other features — not just one. The apartment example makes this concrete: to value `cat-banned`, the book lists all 8 coalitions of the other three feature values (`{}`, `{park-nearby}`, `{area-50}`, …, `{park-nearby, area-50, floor-2nd}`) and evaluates the prediction with and without `cat-banned` added to each.</span>

Các đặc trưng "vắng mặt" không bị xóa khỏi đầu vào của mô hình — mô hình không thể nhận một hàng dữ liệu có chỗ trống. Chúng được **mô phỏng** bằng cách thay giá trị của chúng bằng giá trị từ một quan sát được rút ngẫu nhiên trong dữ liệu (lấy mẫu theo phân phối biên), rồi lấy trung bình qua nhiều lần rút như vậy. Chính bước thay thế này là nơi vấn đề đặc trưng tương quan xuất hiện: nếu các giá trị được mượn mâu thuẫn với các giá trị đang có mặt, mô hình sẽ bị truy vấn trên những điểm dữ liệu phi thực tế (xem [[shapley-values]], [[permutation-feature-importance]]).<br><span class="en">"Absent" features are not deleted from the model input — a model can't take a row with holes in it. They are **simulated** by replacing their values with values from a randomly drawn instance of the data (marginal sampling), and averaging over many such draws. That replacement step is where the correlated-feature problem enters: if the donor values clash with the present ones, the model is queried on unrealistic data points (see [[shapley-values]], [[permutation-feature-importance]]).</span>

## Vector liên minh trong SHAP - <span class="en">Coalition vectors in SHAP</span>

[[shap]] (Ch. 18) viết một liên minh dưới dạng **vector liên minh** (coalition vector) nhị phân $\mathbf{z}' \in \{0,1\}^M$ — 1 nghĩa là có mặt, 0 nghĩa là vắng mặt — và ánh xạ nó trở lại một đầu vào thực bằng $h_\mathbf{x}(\mathbf{z}')$. Điều này cho phép SHAP viết lời giải thích như một mô hình cộng tính trên vector liên minh, $g(\mathbf{z}') = \phi_0 + \sum_j \phi_j z_j'$, cùng dạng hàm với mô hình thay thế của [[lime]]. KernelSHAP lấy mẫu các vector liên minh và gán trọng số cho chúng bằng kernel SHAP, vốn ưu tiên các liên minh rất nhỏ và rất lớn; còn bộ ước lượng hoán vị thì xây dựng các liên minh dần dần theo các thứ tự đặc trưng ngẫu nhiên.<br><span class="en">[[shap]] (Ch. 18) writes a coalition as a binary **coalition vector** $\mathbf{z}' \in \{0,1\}^M$ — 1 means present, 0 means absent — and maps it back to a real input with $h_\mathbf{x}(\mathbf{z}')$. This is what lets SHAP write the explanation as an additive model over the coalition vector, $g(\mathbf{z}') = \phi_0 + \sum_j \phi_j z_j'$, which is the same functional form as [[lime]]'s surrogate. KernelSHAP samples coalition vectors and weights them with the SHAP kernel, which favors very small and very large coalitions; the permutation estimator instead builds coalitions incrementally along random feature orderings.</span>

## Vì sao số lượng liên minh quan trọng - <span class="en">Why the count matters</span>

Vì số liên minh tăng theo $2^M$, tính toán chính xác chỉ khả thi với một số ít đặc trưng. Mọi bộ ước lượng thực tế — lấy mẫu Monte Carlo ở Ch. 17, KernelSHAP, phương pháp hoán vị, TreeSHAP ở Ch. 18 — đều là chiến lược để tránh phải liệt kê toàn bộ các liên minh.<br><span class="en">Because the number of coalitions grows as $2^M$, exact computation is only feasible for a handful of features. Every practical estimator — Monte Carlo sampling in Ch. 17, KernelSHAP, the permutation method, TreeSHAP in Ch. 18 — is a strategy for avoiding a full enumeration of coalitions.</span>

## Liên quan - <span class="en">Related</span>

- [[shapley-values]]<br><span class="en">[[shapley-values]]</span>
- [[shap]]<br><span class="en">[[shap]]</span>
- [[shapley-axioms]] — các thuộc tính công bằng được định nghĩa trên các liên minh<br><span class="en">[[shapley-axioms]] — the fairness properties defined over coalitions</span>
- [[lime]] — mô hình thay thế có dạng cộng tính mà vector liên minh của SHAP tái tạo lại<br><span class="en">[[lime]] — the surrogate whose additive form SHAP's coalition vectors reproduce</span>
- [[functional-decomposition]] — phân rã một dự đoán theo các tập con đặc trưng với tinh thần tương tự<br><span class="en">[[functional-decomposition]] — decomposes a prediction over feature subsets in a similar spirit</span>
- [[lime-vs-shap]]<br><span class="en">[[lime-vs-shap]]</span>
