---
title: "Lời giải thích phản thực và neo (anchor) (cùng LIME)"
category: comparisons
status: fleshed-out
tags: [comparison, local-agnostic, rules, counterfactual, recourse]
updated: 2026-12-02
lang: vi
---

# Lời giải thích phản thực và neo (anchor) (cùng LIME) - <span class="en">Counterfactuals vs Anchors (and LIME)</span>

Nguồn: Ch. 14, 15, 16 của sách ([raw Ch. 14](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch14), [raw Ch. 15](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch15), [raw Ch. 16](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch16))<br><span class="en">Sources: Ch. 14, 15, 16 of the book ([raw Ch. 14](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch14), [raw Ch. 15](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch15), [raw Ch. 16](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch16))</span>

Hai kiểu lời giải thích cục bộ không tạo ra trọng số cho đặc trưng. Ch. 15 gọi neo là "đối lập của lời giải thích phản thực", và cặp đôi này khớp nhau hoàn toàn:<br><span class="en">Two local explanations that don't produce feature weights. Ch. 15 calls anchors "the opposite of counterfactuals", and the pairing is exact:</span>

- một **lời giải thích phản thực** (counterfactual) cho biết *thay đổi tối thiểu nào sẽ làm lật dự đoán* — rìa của quyết định hiện tại;<br><span class="en">a **counterfactual** says *what minimal change would flip the prediction* — the edge of the current decision;</span>
- một **neo** (anchor) cho biết *những điều kiện nào là đủ để giữ nguyên dự đoán* — vùng mà mọi thứ khác đều không quan trọng.<br><span class="en">an **anchor** says *which conditions are enough to keep the prediction* — the region where nothing else matters.</span>

[[lime]] đứng cạnh cả hai như câu trả lời cục bộ kinh điển thứ ba, giải thích dự đoán bằng trọng số thay vì một ranh giới hay một vùng.<br><span class="en">[[lime]] sits beside both as the third classic local answer, explaining the prediction with weights instead of a boundary or a region.</span>

## Nhìn tổng quan - <span class="en">At a glance</span>

|  | [[counterfactual-explanations]] (Ch. 15)<br><span class="en">[[counterfactual-explanations]] (Ch. 15)</span> | [[anchors]] (Ch. 16)<br><span class="en">[[anchors]] (Ch. 16)</span> | [[lime]] (Ch. 14)<br><span class="en">[[lime]] (Ch. 14)</span> |
|---|---|---|---|
| Đầu ra<br><span class="en">Output</span> | một hoặc nhiều quan sát thay thế ("nếu thu nhập cao hơn €10,000 → được duyệt")<br><span class="en">one or more alternative instances ("if income were €10,000 higher → approved")</span> | luật IF-THEN kèm độ chính xác (precision) và độ bao phủ (coverage)<br><span class="en">IF-THEN rule with precision and coverage</span> | trọng số của một mô hình thay thế tuyến tính cục bộ<br><span class="en">weights of a local linear surrogate</span> |
| Câu hỏi được trả lời<br><span class="en">Question answered</span> | cần thay đổi điều gì?<br><span class="en">what would have to change?</span> | điều gì là đủ cho kết quả này?<br><span class="en">what is enough for this outcome?</span> | mỗi đặc trưng đã đẩy dự đoán đi bao nhiêu?<br><span class="en">how much did each feature push the prediction?</span> |
| Lời giải thích là<br><span class="en">Explanation is</span> | một dự đoán thật của mô hình tại một điểm mới<br><span class="en">a real model prediction on a new point</span> | một luật được kiểm chứng với các dự đoán của mô hình<br><span class="en">a rule checked against model predictions</span> | một phép xấp xỉ của mô hình<br><span class="en">an approximation of the model</span> |
| Độ trung thực<br><span class="en">Faithfulness</span> | chính xác (không có mô hình thay thế)<br><span class="en">exact (no surrogate)</span> | được bảo đảm bởi ngưỡng độ chính xác $\tau$<br><span class="en">guaranteed by a precision threshold $\tau$</span> | phụ thuộc vào độ rộng kernel; không có bảo đảm<br><span class="en">depends on kernel width; no guarantee</span> |
| Phạm vi<br><span class="en">Scope</span> | một quan sát, một lần lật<br><span class="en">one instance, one flip</span> | được nêu rõ qua độ bao phủ: luật áp dụng cho những quan sát nào khác<br><span class="en">stated by coverage: which other instances the rule covers</span> | một vùng lân cận ngầm định<br><span class="en">an implicit neighborhood</span> |
| Tính đa nghiệm<br><span class="en">Multiplicity</span> | nhiều câu trả lời hợp lệ ([[rashomon-effect]])<br><span class="en">many valid answers ([[rashomon-effect]])</span> | có thể ra các luật khác nhau tùy thiết lập tìm kiếm<br><span class="en">different rules possible depending on search settings</span> | một câu trả lời mỗi lần chạy, nhưng không ổn định giữa các lần chạy<br><span class="en">one answer per run, but unstable across runs</span> |
| Cách tìm<br><span class="en">Search</span> | tối ưu hóa (hàm mất mát của Wachter et al.; tìm kiếm đa mục tiêu của Dandl et al. với NSGA-II; Growing Spheres)<br><span class="en">optimization (Wachter et al. loss; multi-objective search by Dandl et al. with NSGA-II; Growing Spheres)</span> | beam search với multi-armed bandit (KL-LUCB)<br><span class="en">beam search with multi-armed bandits (KL-LUCB)</span> | hồi quy có trọng số trên các mẫu nhiễu<br><span class="en">weighted regression on perturbed samples</span> |
| Loại bài toán<br><span class="en">Model task</span> | phân loại và hồi quy (giá trị hoặc ngưỡng mong muốn)<br><span class="en">classification and regression (desired value or threshold)</span> | phân loại<br><span class="en">classification</span> | phân loại và hồi quy<br><span class="en">classification and regression</span> |
| Dữ liệu<br><span class="en">Data</span> | chủ yếu dữ liệu dạng bảng<br><span class="en">tabular mostly</span> | dữ liệu dạng bảng là trường hợp tự nhiên; các miền khác cần hàm tạo nhiễu riêng, và độ bao phủ không rõ ràng với hình ảnh<br><span class="en">tabular is the natural case; other domains need their own perturbation function, and coverage is unclear for images</span> | dạng bảng, văn bản, hình ảnh<br><span class="en">tabular, text, images</span> |
| Đối tượng chính<br><span class="en">Main audience</span> | người chịu quyết định ([[recourse]])<br><span class="en">decision subjects ([[recourse]])</span> | người dùng cần một luật kiểm chứng được<br><span class="en">users who need a checkable rule</span> | nhà khoa học dữ liệu<br><span class="en">data scientists</span> |

## Điều gì làm nên một lời giải thích tốt ở mỗi loại - <span class="en">What makes each one good</span>

**Lời giải thích phản thực** (Ch. 15) được đánh giá theo bốn tiêu chí: phải tạo ra dự đoán mong muốn, gần với quan sát gốc, thay đổi ít đặc trưng ([[sparsity]]), và có giá trị đặc trưng khả dĩ. Phương pháp của Wachter chỉ tối ưu hai tiêu chí đầu; phương pháp đa mục tiêu của Dandl et al. bao quát cả bốn và trả về một tập đa dạng. Chúng mang tính tương phản và chọn lọc — hai thuộc tính mà [[interpretability]] (Ch. 2) đặt lên hàng đầu cho lời giải thích thân thiện với con người.<br><span class="en">**Counterfactuals** (Ch. 15) are judged on four criteria: they must produce the desired prediction, stay close to the original instance, change few features ([[sparsity]]), and have likely feature values. The Wachter method optimizes only the first two; the multi-objective method by Dandl et al. covers all four and returns a diverse set. They are contrastive and selective — the two properties [[interpretability]] (Ch. 2) puts at the top of human-friendly explanations.</span>

**Neo** (Ch. 16) được đánh giá theo **độ chính xác** (dự đoán giữ nguyên thường xuyên đến đâu khi luật được thỏa) và **độ bao phủ** (luật áp dụng cho bao nhiêu phần của không gian nhiễu). Việc đòi hỏi độ chính xác ≥ τ khiến chúng "trung thực ngay từ thiết kế"; độ bao phủ cho biết luật có thể được dùng lại đến đâu, đó là điều mà trọng số của LIME không có.<br><span class="en">**Anchors** (Ch. 16) are judged on **precision** (how often the prediction stays the same when the rule holds) and **coverage** (how much of the perturbation space the rule applies to). Requiring precision ≥ τ makes them "faithful by design"; coverage tells you how far the rule can be reused, which is what LIME's weights lack.</span>

## Khi nào dùng cái nào - <span class="en">When to use which</span>

| Tình huống<br><span class="en">Situation</span> | Dùng<br><span class="en">Use</span> |
|---|---|
| Một người cần biết làm thế nào để có kết quả khác<br><span class="en">A person needs to know how to get a different outcome</span> | lời giải thích phản thực<br><span class="en">counterfactuals</span> |
| Giải thích một sự từ chối mà không tiết lộ mô hình<br><span class="en">Explain a rejection without revealing the model</span> | lời giải thích phản thực (chỉ cần dự đoán)<br><span class="en">counterfactuals (only predictions are needed)</span> |
| Đưa ra một luật mà người vận hành có thể đối chiếu với các trường hợp mới<br><span class="en">Give a rule that operators can check against new cases</span> | neo<br><span class="en">anchors</span> |
| Kiểm tra độ bền vững: những đặc trưng nào có thể thay đổi mà không gây tác động?<br><span class="en">Test robustness: which features can vary without effect?</span> | neo<br><span class="en">anchors</span> |
| Bức tranh nhanh theo từng đặc trưng, kể cả văn bản và hình ảnh<br><span class="en">Quick per-feature picture, including text and images</span> | LIME (hoặc SHAP, xem [[lime-vs-shap]])<br><span class="en">LIME (or SHAP, see [[lime-vs-shap]])</span> |
| Biến mục tiêu hồi quy<br><span class="en">Regression target</span> | lời giải thích phản thực với một giá trị hoặc ngưỡng mong muốn, hoặc LIME/SHAP<br><span class="en">counterfactuals with a desired value or threshold, or LIME/SHAP</span> |

## Cạm bẫy - <span class="en">Pitfalls</span>

- **Lời giải thích phản thực:** có nhiều câu trả lời hợp lệ như nhau — quyết định trước sẽ báo cáo bao nhiêu và chọn thế nào; giới hạn ở những đặc trưng người đó thực sự thay đổi được; lời giải thích phản thực mô tả mô hình, không phải thế giới.<br><span class="en">**Counterfactuals:** many equally valid answers — decide up front how many to report and how to pick; restrict to features the person can actually change; a counterfactual describes the model, not the world.</span>
- **Neo:** cần rời rạc hóa đặc trưng và một phân phối nhiễu hợp lý; cần nhiều lần gọi mô hình; thừa hưởng sự mất cân bằng lớp từ không gian nhiễu; độ chính xác và độ bao phủ phụ thuộc vào phân phối đó.<br><span class="en">**Anchors:** need discretized features and a sensible perturbation distribution; many model calls; inherits class imbalance from the perturbation space; precision and coverage depend on that distribution.</span>
- **Cả hai:** thăm dò mô hình bằng các điểm tổng hợp, nên lựa chọn về điều gì được coi là "thực tế" định hình câu trả lời.<br><span class="en">**Both:** probe the model with synthetic points, so the choice of what counts as "realistic" shapes the answer.</span>
- **LIME:** vùng lân cận (độ rộng kernel) là tùy ý và có thể đảo ngược kết luận; đừng dùng nó để thay thế cho một trong hai phương pháp trên.<br><span class="en">**LIME:** neighborhood (kernel width) is arbitrary and can flip conclusions; don't use it as a stand-in for either of the above.</span>

## Liên quan - <span class="en">Related</span>

- [[counterfactual-explanations]]<br><span class="en">[[counterfactual-explanations]]</span>
- [[anchors]]<br><span class="en">[[anchors]]</span>
- [[lime]]<br><span class="en">[[lime]]</span>
- [[recourse]]<br><span class="en">[[recourse]]</span>
- [[rashomon-effect]]<br><span class="en">[[rashomon-effect]]</span>
- [[sparsity]]<br><span class="en">[[sparsity]]</span>
- [[fidelity]]<br><span class="en">[[fidelity]]</span>
- [[stakeholder]]<br><span class="en">[[stakeholder]]</span>
- [[decision-rules]] — phiên bản toàn cục, dạng mô hình diễn giải được, của các luật IF-THEN<br><span class="en">[[decision-rules]] — the global, interpretable-model version of IF-THEN rules</span>
- [[lime-vs-shap]]<br><span class="en">[[lime-vs-shap]]</span>
- [[method-map]]<br><span class="en">[[method-map]]</span>
