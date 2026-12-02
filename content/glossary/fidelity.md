---
title: "Độ trung thực (Fidelity)"
category: glossary
chapter: 2, 14, 16, 25, 32
status: fleshed-out
tags: [glossary, evaluation, explanation-theory]
updated: 2026-12-02
lang: vi
---

# Độ trung thực (Fidelity) - <span class="en">Fidelity</span>

Nguồn: Ch. 2, 14, 16, 25, 32 của sách ([raw Ch. 2](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch02), [raw Ch. 14](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch14), [raw Ch. 25](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch25), [raw Ch. 32](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch32))<br><span class="en">Source: Ch. 2, 14, 16, 25, 32 of the book ([raw Ch. 2](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch02), [raw Ch. 14](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch14), [raw Ch. 25](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch25), [raw Ch. 32](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch32))</span>

Mức độ một lời giải thích xấp xỉ được các dự đoán của mô hình mà nó giải thích. Độ trung thực (fidelity) nói về *mô hình*, không phải về thế giới: một lời giải thích có thể hoàn toàn trung thực với một mô hình mà bản thân mô hình đó lại sai về thực tế. Đó là điều phân biệt độ trung thực với **độ chính xác** (accuracy) (mức độ lời giải thích dự đoán đúng kết quả thực) — Ch. 32 lưu ý rằng hai khái niệm này chỉ trùng nhau khi mô hình chính xác và lời giải thích trung thực.<br><span class="en">How well an explanation approximates the predictions of the model it explains. Fidelity is about the *model*, not the world: an explanation can be perfectly faithful to a model that is itself wrong about reality. That is what separates fidelity from **accuracy** (how well the explanation predicts the real outcome) — Ch. 32 notes the two coincide only when the model is accurate and the explanation is faithful.</span>

## Nơi khái niệm xuất hiện - <span class="en">Where it appears</span>

- **[[interpretability]] (Ch. 2)** — độ trung thực là tên gọi trong ML cho "tính chân thực" của một lời giải thích. Điểm đáng chú ý từ tài liệu khoa học xã hội: con người coi trọng tính chân thực *kém hơn* tính chọn lọc, tính tương phản và sự phù hợp xã hội, nên một lời giải thích trung thực chưa chắc đã là lời giải thích tốt.<br><span class="en">**[[interpretability]] (Ch. 2)** — fidelity is the ML name for the "truthfulness" of an explanation. The twist from the social-science literature: humans value truthfulness *less* than selectivity, contrast and social fit, so a faithful explanation is not automatically a good one.</span>
- **[[evaluation]] (Ch. 32)** — độ trung thực là một trong các thuộc tính được liệt kê của từng lời giải thích riêng lẻ, được gọi là một trong những thuộc tính quan trọng nhất vì một lời giải thích không trung thực chẳng cho biết gì về mô hình. Chương này cũng phân biệt **độ trung thực cục bộ** (chỉ trung thực gần một quan sát hoặc một tập con) với độ trung thực toàn cục.<br><span class="en">**[[evaluation]] (Ch. 32)** — fidelity is one of the listed properties of individual explanations, called one of the most important because an unfaithful explanation tells you nothing about the model. The chapter also distinguishes **local fidelity** (faithful only near one instance or subset) from global fidelity.</span>
- **[[lime]] (Ch. 14)** — LIME tối ưu độ trung thực *cục bộ* trên các mẫu nhiễu quanh quan sát và đánh đổi nó với [[sparsity]]: chọn số đặc trưng $K$ nhỏ hơn giúp mô hình thay thế dễ đọc hơn nhưng kém trung thực hơn. Người dùng, chứ không phải phương pháp, phải chọn điểm thỏa hiệp đó.<br><span class="en">**[[lime]] (Ch. 14)** — LIME optimizes *local* fidelity on perturbed samples around the instance and trades it against [[sparsity]]: choosing a smaller number of features $K$ makes the surrogate easier to read but less faithful. The user, not the method, has to pick that compromise.</span>
- **[[anchors]] (Ch. 16)** — độ trung thực trở thành một ràng buộc cứng: một luật chỉ được trả về nếu độ chính xác (precision) của nó (tức độ trung thực cục bộ) đạt ngưỡng $\tau$. Đây là lý do cuốn sách gọi neo (anchor) là "trung thực ngay từ thiết kế".<br><span class="en">**[[anchors]] (Ch. 16)** — fidelity becomes a hard constraint: a rule is only returned if its precision (local fidelity) reaches the threshold $\tau$. This is why the book calls anchors "faithful by design."</span>
- **[[surrogate-models]] (Ch. 25)** — độ trung thực toàn cục được đo trực tiếp bằng $R^2$ giữa dự đoán của mô hình thay thế và của hộp đen. $R^2$ cao cho phép diễn giải mô hình thay thế thay cho mô hình gốc; giá trị thấp nghĩa là mô hình thay thế đang mô tả một thứ khác.<br><span class="en">**[[surrogate-models]] (Ch. 25)** — global fidelity is measured directly with an $R^2$ between surrogate and black-box predictions. A high $R^2$ licenses interpreting the surrogate in place of the model; a low one means the surrogate describes something else.</span>

## Cạm bẫy - <span class="en">Pitfalls</span>

- Độ trung thực luôn tương đối với một phân phối dữ liệu. Một mô hình thay thế có thể trung thực trên dữ liệu huấn luyện nhưng không trung thực ở những vùng mà mô hình sau này được áp dụng, và "lân cận" của một lời giải thích cục bộ (ví dụ độ rộng kernel của LIME) ngầm quyết định nơi độ trung thực được kiểm tra.<br><span class="en">Fidelity is always relative to a data distribution. A surrogate can be faithful on the training data but not in regions the model is later applied to, and a local explanation's "neighborhood" (e.g. LIME's kernel width) silently defines where fidelity was checked.</span>
- Độ trung thực cao không có nghĩa là lời giải thích dễ hiểu — sự đánh đổi với tính đơn giản là mâu thuẫn trung tâm của mọi phương pháp mô hình thay thế.<br><span class="en">High fidelity does not mean the explanation is easy to understand — the trade-off with simplicity is the central tension of every surrogate method.</span>
- Các phương pháp chỉ truy vấn mô hình (ví dụ [[counterfactual-explanations]]) né được câu hỏi này: một lời giải thích phản thực là một dự đoán thật của mô hình, nên không có phép xấp xỉ nào có thể có độ trung thực thấp.<br><span class="en">Methods that only query the model (e.g. [[counterfactual-explanations]]) sidestep the question: a counterfactual is a real model prediction, so there is no approximation whose fidelity could be low.</span>

## Liên quan - <span class="en">Related</span>

- [[interpretability]]<br><span class="en">[[interpretability]]</span>
- [[evaluation]]<br><span class="en">[[evaluation]]</span>
- [[lime]]<br><span class="en">[[lime]]</span>
- [[anchors]]<br><span class="en">[[anchors]]</span>
- [[surrogate-models]]<br><span class="en">[[surrogate-models]]</span>
- [[sparsity]]<br><span class="en">[[sparsity]]</span>
- [[black-box]]<br><span class="en">[[black-box]]</span>
- [[lime-vs-shap]]<br><span class="en">[[lime-vs-shap]]</span>
