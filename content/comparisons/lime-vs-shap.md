---
title: "LIME và SHAP"
category: comparisons
status: fleshed-out
tags: [comparison, local-agnostic, feature-attribution, surrogate, game-theory]
updated: 2026-12-02
lang: vi
---

# LIME và SHAP - <span class="en">LIME vs SHAP</span>

Nguồn: Ch. 14, 17, 18 của sách ([raw Ch. 14](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch14), [raw Ch. 17](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch17), [raw Ch. 18](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch18))<br><span class="en">Sources: Ch. 14, 17, 18 of the book ([raw Ch. 14](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch14), [raw Ch. 17](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch17), [raw Ch. 18](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch18))</span>

Hai phương pháp phân bổ cục bộ, độc lập với mô hình (model-agnostic) được dùng nhiều nhất. Cả hai đều trả lời câu hỏi "mỗi đặc trưng (feature) đã đẩy *dự đoán này* đi bao nhiêu?" bằng một con số cho mỗi đặc trưng, và cả hai đều có thể viết dưới dạng cùng một mô hình cộng tính trên một vector nhị phân "có mặt/vắng mặt". Chúng khác nhau ở ý nghĩa mà con số đó được kỳ vọng mang và ở những gì được bảo đảm về nó.<br><span class="en">The two most used local, model-agnostic attribution methods. Both answer "how much did each feature push *this* prediction?" with one number per feature, and both can be written as the same additive model over a binary "present/absent" vector. They differ in what that number is supposed to mean and in what is guaranteed about it.</span>

## Nhìn tổng quan - <span class="en">At a glance</span>

|  | [[lime]] (Ch. 14)<br><span class="en">[[lime]] (Ch. 14)</span> | [[shap]] / [[shapley-values]] (Ch. 17–18)<br><span class="en">[[shap]] / [[shapley-values]] (Ch. 17–18)</span> |
|---|---|---|
| Các con số là gì<br><span class="en">What the numbers are</span> | hệ số của một mô hình thay thế (surrogate) cục bộ, thưa, có trọng số<br><span class="en">coefficients of a weighted, sparse local surrogate</span> | giá trị Shapley: phần chia công bằng của dự đoán trừ dự đoán trung bình<br><span class="en">Shapley values: fair shares of prediction minus average prediction</span> |
| Lý thuyết<br><span class="en">Theory</span> | không có lý thuyết nào cho thấy vì sao một phép khớp tuyến tính cục bộ lại đúng<br><span class="en">none for why a local linear fit should be right</span> | bốn [[shapley-axioms]]; nghiệm duy nhất thỏa mãn chúng<br><span class="en">four [[shapley-axioms]]; the unique solution satisfying them</span> |
| Tổng các giá trị phân bổ<br><span class="en">Sum of attributions</span> | không có ràng buộc<br><span class="en">no constraint</span> | bằng $\hat{f}(\mathbf{x}) - \mathbb{E}[\hat{f}(X)]$ (Hiệu quả / độ chính xác cục bộ)<br><span class="en">equals $\hat{f}(\mathbf{x}) - \mathbb{E}[\hat{f}(X)]$ (Efficiency / local accuracy)</span> |
| Điểm tham chiếu<br><span class="en">Reference point</span> | vùng lân cận nhiễu được xác định bởi độ rộng kernel<br><span class="en">the perturbation neighborhood defined by a kernel width</span> | một bộ dữ liệu nền (background) ("dự đoán trung bình")<br><span class="en">a background dataset (the "average prediction")</span> |
| Gán trọng số cho mẫu<br><span class="en">Sample weighting</span> | theo độ gần với $\mathbf{x}$ (càng gần càng nặng)<br><span class="en">by proximity to $\mathbf{x}$ (closer = heavier)</span> | kernel SHAP theo kích thước [[coalition]] (liên minh rất nhỏ và rất lớn nặng nhất)<br><span class="en">SHAP kernel by [[coalition]] size (very small and very large coalitions heaviest)</span> |
| [[sparsity]]<br><span class="en">[[sparsity]]</span> | có sẵn: người dùng cố định $K$ đặc trưng<br><span class="en">built in: user fixes $K$ features</span> | mọi đặc trưng đều nhận một giá trị; có thể dùng biến thể $L_1$ nhưng khi đó không còn rõ là giá trị Shapley<br><span class="en">all features get a value; $L_1$ variant possible but no longer clearly a Shapley value</span> |
| Độ ổn định<br><span class="en">Stability</span> | đã biết là thay đổi giữa các lần chạy và giữa các quan sát gần nhau<br><span class="en">known to vary between runs and between close instances</span> | ổn định nếu đủ mẫu; chính xác với mô hình cây (TreeSHAP)<br><span class="en">stable given enough samples; exact for trees (TreeSHAP)</span> |
| Loại dữ liệu<br><span class="en">Data types</span> | dạng bảng, văn bản, hình ảnh (superpixel)<br><span class="en">tabular, text, images (superpixels)</span> | mọi loại, nhưng chủ yếu dùng cho dữ liệu dạng bảng<br><span class="en">any, but mostly used on tabular data</span> |
| Chi phí<br><span class="en">Cost</span> | một lần khớp mô hình thay thế cho mỗi quan sát<br><span class="en">one surrogate fit per instance</span> | KernelSHAP chậm; TreeSHAP nhanh cho mô hình tổ hợp cây; bộ ước lượng hoán vị độc lập với mô hình<br><span class="en">KernelSHAP slow; TreeSHAP fast for tree ensembles; permutation estimator model-agnostic</span> |
| Dùng ở mức toàn cục<br><span class="en">Global use</span> | không được thiết kế cho việc này<br><span class="en">not designed for it</span> | có: biểu đồ tầm quan trọng, tóm tắt, phụ thuộc, tương tác từ cùng các giá trị<br><span class="en">yes: importance, summary, dependence, interaction plots from the same values</span> |

## Một khung chung, hai quy tắc gán trọng số - <span class="en">One framework, two weighting rules</span>

Nhận xét then chốt của cuốn sách (Ch. 18) là KernelSHAP *chính là* LIME với những lựa chọn cụ thể: lấy mẫu vector liên minh, ánh xạ chúng thành đầu vào, khớp một mô hình tuyến tính có trọng số, đọc ra các hệ số. Dùng kernel độ gần của LIME thì được LIME; dùng kernel SHAP thì được đúng giá trị Shapley. Vì vậy khác biệt không nằm ở cơ chế mà ở cách gán trọng số — và trọng số SHAP được suy ra từ một chứng minh về tính công bằng, trong khi độ rộng kernel của LIME là một lựa chọn tùy ý có thể làm đổi dấu một lời giải thích (Ch. 14).<br><span class="en">The book's key observation (Ch. 18) is that KernelSHAP *is* LIME with specific choices: sample coalition vectors, map them to inputs, fit a weighted linear model, read off the coefficients. With LIME's proximity kernel you get LIME; with the SHAP kernel you get Shapley values exactly. So the difference is not the machinery but the weighting — and the SHAP weighting is the one derived from a fairness proof, while LIME's kernel width is an arbitrary choice that can flip the sign of an explanation (Ch. 14).</span>

## Điểm yếu chung - <span class="en">Shared weaknesses</span>

- **Đặc trưng tương quan.** LIME lấy mẫu từng đặc trưng một cách độc lập; KernelSHAP và bộ ước lượng hoán vị thay các đặc trưng vắng mặt bằng giá trị từ phân phối biên. Cả hai đều truy vấn mô hình tại những điểm phi thực tế khi các đặc trưng tương quan với nhau.<br><span class="en">**Correlated features.** LIME samples each feature independently; KernelSHAP and the permutation estimator replace absent features with values from the marginal distribution. Both query the model on unrealistic points when features are correlated.</span>
- **Có thể bị thao túng.** Slack et al. (2020), được dẫn ở cả hai chương, xây dựng các mô hình che giấu sự thiên lệch của mình trước LIME và SHAP bằng cách nhận ra các mẫu nằm ngoài phân phối mà các phương pháp này tạo ra.<br><span class="en">**Manipulable.** Slack et al. (2020), cited in both chapters, build models that hide their bias from LIME and SHAP by detecting the off-distribution samples these methods generate.</span>
- **Không mang tính nhân quả, không phải "tác động của việc bỏ đặc trưng".** Cả hai mô tả hành vi của mô hình quanh một quan sát so với một mốc tham chiếu nào đó, chứ không phải điều sẽ xảy ra ngoài đời thực hay sau khi huấn luyện lại.<br><span class="en">**Not causal, not "the effect of removing the feature".** Both describe the model's behavior around one instance relative to some reference, not what would happen in the world or after retraining.</span>

## Khi nào dùng cái nào - <span class="en">When to use which</span>

| Tình huống<br><span class="en">Situation</span> | Nên chọn<br><span class="en">Prefer</span> | Lý do<br><span class="en">Why</span> |
|---|---|---|
| Cần các con số cộng lại khớp và bảo vệ được (kiểm toán, quy định)<br><span class="en">Need numbers that add up and can be defended (audit, regulation)</span> | SHAP<br><span class="en">SHAP</span> | tiên đề Hiệu quả và các tiên đề khác cho một định nghĩa về "công bằng"<br><span class="en">Efficiency and the axioms give a definition of "fair"</span> |
| Cần một lời giải thích ngắn cho người không chuyên<br><span class="en">Need a short explanation for a lay audience</span> | LIME (hoặc SHAP thưa)<br><span class="en">LIME (or sparse SHAP)</span> | lời giải thích chọn lọc với ít đặc trưng; chính Ch. 17 khuyên dùng LIME trong trường hợp này<br><span class="en">selective explanations with few features; Ch. 17 itself recommends LIME here</span> |
| Mô hình tổ hợp cây (XGBoost, rừng ngẫu nhiên)<br><span class="en">Tree ensemble (XGBoost, random forest)</span> | SHAP (TreeSHAP)<br><span class="en">SHAP (TreeSHAP)</span> | nhanh và chính xác<br><span class="en">fast and exact</span> |
| Bộ phân loại văn bản hoặc hình ảnh, xem nhanh<br><span class="en">Text or image classifier, quick look</span> | LIME<br><span class="en">LIME</span> | nhiễu tự nhiên (xóa từ, superpixel)<br><span class="en">natural perturbations (word removal, superpixels)</span> |
| Muốn góc nhìn cục bộ *và* toàn cục khớp nhau<br><span class="en">Want local *and* global views that agree</span> | SHAP<br><span class="en">SHAP</span> | các biểu đồ toàn cục là tổng hợp của chính các giá trị Shapley đó<br><span class="en">global plots are aggregates of the same Shapley values</span> |
| Cần một luật có phạm vi hiệu lực thay vì trọng số<br><span class="en">Need a rule with a validity scope instead of weights</span> | không cái nào — [[anchors]]<br><span class="en">neither — [[anchors]]</span> | xem [[counterfactuals-vs-anchors]]<br><span class="en">see [[counterfactuals-vs-anchors]]</span> |

## Danh sách cạm bẫy cần kiểm tra - <span class="en">Pitfalls checklist</span>

- Chạy LIME nhiều lần và với nhiều độ rộng kernel; nếu lời giải thích thay đổi, đừng báo cáo kết quả của một lần chạy.<br><span class="en">Run LIME several times and with several kernel widths; if the explanation changes, don't report one run.</span>
- Nêu rõ bộ dữ liệu nền của SHAP: giá trị Shapley là phép tương phản với bộ dữ liệu đó, và thay đổi khi nó thay đổi.<br><span class="en">State the SHAP background dataset: Shapley values are contrasts against it, and change when it changes.</span>
- Với TreeSHAP phụ thuộc đường đi, các đặc trưng tương quan nhưng không được dùng có thể nhận giá trị khác 0 (Ch. 18).<br><span class="en">With path-dependent TreeSHAP, correlated but unused features can get non-zero values (Ch. 18).</span>
- Một giá trị phân bổ cho biết điều gì đã dẫn đến dự đoán, chứ không cho biết nên thay đổi gì — cho việc đó, xem [[recourse]].<br><span class="en">An attribution says what drove a prediction, not what to change — for that, see [[recourse]].</span>

## Liên quan - <span class="en">Related</span>

- [[lime]]<br><span class="en">[[lime]]</span>
- [[shap]]<br><span class="en">[[shap]]</span>
- [[shapley-values]]<br><span class="en">[[shapley-values]]</span>
- [[shapley-axioms]]<br><span class="en">[[shapley-axioms]]</span>
- [[coalition]]<br><span class="en">[[coalition]]</span>
- [[fidelity]]<br><span class="en">[[fidelity]]</span>
- [[sparsity]]<br><span class="en">[[sparsity]]</span>
- [[anchors]]<br><span class="en">[[anchors]]</span>
- [[surrogate-models]]<br><span class="en">[[surrogate-models]]</span>
- [[feature-importance-methods]]<br><span class="en">[[feature-importance-methods]]</span>
- [[method-map]]<br><span class="en">[[method-map]]</span>
