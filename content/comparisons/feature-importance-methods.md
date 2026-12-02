---
title: "Các phương pháp đo tầm quan trọng của đặc trưng: PFI, LOFO và tầm quan trọng SHAP"
category: comparisons
status: fleshed-out
tags: [comparison, global-agnostic, feature-importance, correlation]
updated: 2026-12-02
lang: vi
---

# Các phương pháp đo tầm quan trọng của đặc trưng: PFI, LOFO và tầm quan trọng SHAP - <span class="en">Feature Importance Methods: PFI vs LOFO vs SHAP Importance</span>

Nguồn: Ch. 18, 19, 23, 24 của sách ([raw Ch. 18](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch18), [raw Ch. 23](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch23), [raw Ch. 24](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch24))<br><span class="en">Sources: Ch. 18, 19, 23, 24 of the book ([raw Ch. 18](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch18), [raw Ch. 23](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch23), [raw Ch. 24](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch24))</span>

"Đặc trưng nào quan trọng nhất?" nghe như một câu hỏi duy nhất, nhưng cuốn sách đưa ra nhiều thước đo định nghĩa *quan trọng* theo những cách khác nhau. Chọn một thước đo là chọn một định nghĩa.<br><span class="en">"Which features matter most?" sounds like one question, but the book offers several measures that define *matter* differently. Picking one is picking a definition.</span>

## Ba định nghĩa về "quan trọng" - <span class="en">Three definitions of "important"</span>

|  | [[permutation-feature-importance]] (PFI, Ch. 23)<br><span class="en">[[permutation-feature-importance]] (PFI, Ch. 23)</span> | [[lofo-importance]] (LOFO, Ch. 24)<br><span class="en">[[lofo-importance]] (LOFO, Ch. 24)</span> | Tầm quan trọng SHAP ([[shap]], Ch. 18)<br><span class="en">SHAP importance ([[shap]], Ch. 18)</span> |
|---|---|---|---|
| Câu hỏi được trả lời<br><span class="en">Question answered</span> | sai số của *mô hình đã khớp* tăng bao nhiêu nếu thông tin của đặc trưng này bị phá hủy?<br><span class="en">how much does the *fitted model's* error grow if this feature's information is destroyed?</span> | một mô hình *được huấn luyện không có* đặc trưng này hoạt động kém hơn bao nhiêu?<br><span class="en">how much worse does a model *trained without* this feature perform?</span> | trung bình, giá trị phân bổ của đặc trưng này cho các dự đoán lớn đến đâu?<br><span class="en">how large are this feature's attributions to the predictions, on average?</span> |
| Cơ chế<br><span class="en">Mechanism</span> | xáo trộn cột, dự đoán lại<br><span class="en">shuffle the column, re-predict</span> | bỏ cột, **huấn luyện lại**, đánh giá lại<br><span class="en">drop the column, **retrain**, re-evaluate</span> | trung bình trị tuyệt đối giá trị Shapley trên các quan sát<br><span class="en">mean absolute Shapley value over instances</span> |
| Dựa trên<br><span class="en">Based on</span> | hàm mất mát (cần nhãn thật)<br><span class="en">loss (needs true labels)</span> | hàm mất mát (cần nhãn thật)<br><span class="en">loss (needs true labels)</span> | chỉ đầu ra của mô hình (không cần nhãn)<br><span class="en">model output only (no labels needed)</span> |
| Huấn luyện lại<br><span class="en">Retraining</span> | không<br><span class="en">no</span> | có, một lần cho mỗi đặc trưng<br><span class="en">yes, once per feature</span> | không<br><span class="en">no</span> |
| Đối tượng được diễn giải<br><span class="en">Interprets</span> | mô hình này<br><span class="en">this model</span> | bộ học (learner) nhiều ngang với mô hình<br><span class="en">the learner as much as the model</span> | mô hình này<br><span class="en">this model</span> |
| Dấu<br><span class="en">Sign</span> | ≥ 0 theo kỳ vọng (có thể hơi âm do ngẫu nhiên)<br><span class="en">≥ 0 in expectation (can be slightly negative by chance)</span> | có thể âm rõ rệt (bỏ đặc trưng đi lại tốt hơn)<br><span class="en">can be clearly negative (dropping helps)</span> | luôn ≥ 0 (trị tuyệt đối)<br><span class="en">always ≥ 0 (absolute values)</span> |
| Đặc trưng tương quan<br><span class="en">Correlated features</span> | PFI biên tạo ra các hàng phi thực tế; tầm quan trọng bị chia giữa các đặc trưng tương quan<br><span class="en">marginal PFI creates unrealistic rows; importance is split between correlated features</span> | các đặc trưng gần trùng lặp nhận ≈ 0, vì các đặc trưng khác bù lại cho chúng<br><span class="en">near-duplicates get ≈ 0, since the others cover for them</span> | lấy mẫu theo phân phối biên tạo ra các hàng phi thực tế; công trạng bị chia sẻ<br><span class="en">marginal sampling creates unrealistic rows; credit is shared</span> |
| Quá khớp<br><span class="en">Overfitting</span> | trên dữ liệu kiểm tra, một đặc trưng chỉ dùng để quá khớp nhận ≈ 0<br><span class="en">on test data, a feature used only for overfitting gets ≈ 0</span> | tương tự, khi đo trên dữ liệu kiểm tra<br><span class="en">likewise, measured on test data</span> | có thể cho thấy tác động với những đặc trưng được dùng để quá khớp<br><span class="en">can show an effect for features used for overfitting</span> |
| Chi phí<br><span class="en">Cost</span> | $p$ lượt dự đoán (lặp lại để ổn định)<br><span class="en">$p$ passes of predictions (repeat for stability)</span> | $p$ lần huấn luyện lại đầy đủ<br><span class="en">$p$ full retrains</span> | tốn kém với KernelSHAP; rẻ với TreeSHAP<br><span class="en">expensive with KernelSHAP; cheap with TreeSHAP</span> |
| Bổ sung<br><span class="en">Extras</span> | các biến thể có điều kiện / theo nhóm con<br><span class="en">conditional / subgroup variants</span> | LTFO cho các cặp đặc trưng, chọn biến tuần tự<br><span class="en">LTFO for pairs, sequential selection</span> | cùng các giá trị đó dùng cho biểu đồ tóm tắt, phụ thuộc và tương tác<br><span class="en">same values feed summary, dependence and interaction plots</span> |

Tầm quan trọng dựa trên [[partial-dependence-plot]] (Ch. 19) là lựa chọn thứ tư: độ phân tán của đường PDP. Nó chỉ đo tác động chính và bỏ sót những đặc trưng tác động hoàn toàn thông qua tương tác.<br><span class="en">[[partial-dependence-plot]]-based importance (Ch. 19) is a fourth option: the spread of the PDP curve. It measures only the main effect and misses features that act purely through interactions.</span>

## Biên và có điều kiện: đường ranh giới thực sự - <span class="en">Marginal vs. conditional: the real fault line</span>

Tương quan làm thay đổi ý nghĩa của mọi thước đo:<br><span class="en">Correlation changes the meaning of every measure:</span>

- PFI và SHAP theo phân phối **biên** hỏi mô hình *sử dụng* thông tin của đặc trưng nhiều đến đâu, kể cả khi cùng thông tin đó cũng có trong một đặc trưng tương quan.<br><span class="en">**Marginal** PFI and SHAP ask how much the model *uses* the feature's information, even if the same information is also present in a correlated feature.</span>
- PFI **có điều kiện** và LOFO hỏi đặc trưng đóng góp thêm bao nhiêu *ngoài* những gì các đặc trưng khác đã mang. Một đặc trưng được dùng nhiều vẫn có thể nhận điểm gần 0 nếu tồn tại một "bản sao" tương quan với nó.<br><span class="en">**Conditional** PFI and LOFO ask how much the feature adds *beyond* what the others already carry. A heavily used feature can score near zero if a correlated twin exists.</span>

Các ví dụ của cuốn sách làm cạm bẫy này trở nên cụ thể: trong một mô hình dự báo mưa, thêm nhiệt độ lúc 9 giờ sáng bên cạnh nhiệt độ lúc 8 giờ sáng đẩy cả hai xuống thấp trong bảng xếp hạng PFI (Ch. 23); với LOFO, một cột nhiệt độ bị nhân đôi nhận tầm quan trọng gần 0 (Ch. 24). Không mô hình nào tệ đi — bảng xếp hạng thay đổi vì định nghĩa tương tác với tương quan.<br><span class="en">The book's examples make the pitfall concrete: in a rain model, adding a 9 a.m. temperature next to the 8 a.m. one pushes both down the PFI ranking (Ch. 23); in LOFO a duplicated temperature column gets importance near zero (Ch. 24). Neither model got worse — the ranking changed because the definition interacts with correlation.</span>

## Khi nào dùng cái nào - <span class="en">When to use which</span>

| Mục tiêu<br><span class="en">Goal</span> | Nên chọn<br><span class="en">Prefer</span> | Lý do<br><span class="en">Reason</span> |
|---|---|---|
| Kiểm toán một mô hình đã triển khai mà không huấn luyện lại<br><span class="en">Audit a deployed model without retraining</span> | PFI (trên dữ liệu để riêng)<br><span class="en">PFI (on held-out data)</span> | đo chính mô hình cố định đó; rẻ<br><span class="en">measures the fixed model; cheap</span> |
| Chọn đặc trưng cho mô hình tiếp theo<br><span class="en">Feature selection for the next model</span> | LOFO (tuần tự)<br><span class="en">LOFO (sequential)</span> | hỏi trực tiếp mô hình có tốt hơn khi không có đặc trưng đó không<br><span class="en">asks directly whether the model is better without the feature</span> |
| Tìm hiểu về dữ liệu, mô hình chỉ là phương tiện<br><span class="en">Learn about the data, model is a means</span> | PFI trên dữ liệu kiểm tra, hoặc LOFO<br><span class="en">PFI on test data, or LOFO</span> | các thước đo dựa trên hàm mất mát bỏ qua các đặc trưng bị quá khớp<br><span class="en">loss-based measures ignore overfit features</span> |
| Không có nhãn, hoặc quan tâm đến độ nhạy của đầu ra<br><span class="en">No labels available, or care about output sensitivity</span> | Tầm quan trọng SHAP<br><span class="en">SHAP importance</span> | chỉ cần dự đoán<br><span class="en">needs only predictions</span> |
| Tầm quan trọng cùng với chiều và hình dạng tác động<br><span class="en">Importance plus direction and shape of effects</span> | Biểu đồ tóm tắt SHAP<br><span class="en">SHAP summary plot</span> | một biểu đồ: xếp hạng, dấu, độ phân tán<br><span class="en">one chart: ranking, sign, spread</span> |
| Đặc trưng tương quan<br><span class="en">Correlated features</span> | PFI có điều kiện/theo nhóm con, hoặc báo cáo theo nhóm đặc trưng<br><span class="en">conditional/subgroup PFI, or report groups of features</span> | tránh các hàng phi thực tế và việc chia công trạng tùy tiện<br><span class="en">avoids unrealistic rows and arbitrary splitting</span> |

## Danh sách cạm bẫy cần kiểm tra - <span class="en">Pitfalls checklist</span>

- Tính tầm quan trọng dựa trên hàm mất mát trên **dữ liệu không dùng để huấn luyện**; trên dữ liệu huấn luyện, PFI có thể làm nổi bật những đặc trưng mà mô hình chỉ đơn thuần quá khớp (Ch. 23).<br><span class="en">Compute loss-based importance on **data not used for training**; on training data PFI can flag features the model merely overfits on (Ch. 23).</span>
- Lặp lại các lần hoán vị (PFI) và huấn luyện lại (LOFO) rồi hiển thị độ phân tán — cả hai đều ngẫu nhiên.<br><span class="en">Repeat permutations (PFI) and retrains (LOFO) and show the spread — both are random.</span>
- Kiểm tra tương quan giữa các đặc trưng trước khi đọc bất kỳ bảng xếp hạng nào; cân nhắc tầm quan trọng theo nhóm.<br><span class="en">Check feature correlations before reading any ranking; consider grouped importance.</span>
- Tầm quan trọng không có chiều. Hãy ghép nó với một biểu đồ tác động ([[pdp-ice-ale]]) hoặc biểu đồ phụ thuộc SHAP.<br><span class="en">Importance has no direction. Pair it with an effect plot ([[pdp-ice-ale]]) or SHAP dependence plots.</span>
- Khi có tương tác, tổng các tầm quan trọng không bằng tổng mức sụt giảm hiệu năng; xem [[feature-interaction]] và [[functional-decomposition]] để hiểu vì sao.<br><span class="en">With interactions, importances don't add up to the total performance drop; see [[feature-interaction]] and [[functional-decomposition]] for why.</span>

## Liên quan - <span class="en">Related</span>

- [[permutation-feature-importance]]<br><span class="en">[[permutation-feature-importance]]</span>
- [[lofo-importance]]<br><span class="en">[[lofo-importance]]</span>
- [[shap]]<br><span class="en">[[shap]]</span>
- [[shapley-values]]<br><span class="en">[[shapley-values]]</span>
- [[partial-dependence-plot]]<br><span class="en">[[partial-dependence-plot]]</span>
- [[feature-interaction]]<br><span class="en">[[feature-interaction]]</span>
- [[functional-decomposition]]<br><span class="en">[[functional-decomposition]]</span>
- [[pdp-ice-ale]]<br><span class="en">[[pdp-ice-ale]]</span>
- [[lime-vs-shap]]<br><span class="en">[[lime-vs-shap]]</span>
- [[method-map]]<br><span class="en">[[method-map]]</span>
