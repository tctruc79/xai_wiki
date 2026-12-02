---
title: "Khả năng khắc phục (Recourse)"
category: glossary
chapter: 3, 15
status: fleshed-out
tags: [glossary, actionability, counterfactual]
updated: 2026-12-02
lang: vi
---

# Khả năng khắc phục (Recourse) - <span class="en">Recourse</span>

Nguồn: Ch. 3 và 15 của sách ([raw Ch. 3](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch03), [raw Ch. 15](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch15))<br><span class="en">Source: Ch. 3 and 15 of the book ([raw Ch. 3](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch03), [raw Ch. 15](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch15))</span>

Khả năng của một người chịu ảnh hưởng bởi quyết định của mô hình trong việc **khiếu nại và hành động theo quyết định đó**: biết vì sao quyết định được đưa ra và có thể thay đổi gì để có kết quả khác. Khả năng khắc phục (recourse) là nhu cầu của **người chịu quyết định** (decision subject) trong hệ phân loại [[stakeholder]] — người nộp đơn vay bị từ chối, chứ không phải nhà khoa học dữ liệu hay kiểm toán viên.<br><span class="en">The ability of a person affected by a model's decision to **contest it and act on it**: to learn why the decision was made and what they could change to get a different outcome. Recourse is the need of the **decision subject** in the [[stakeholder]] typology — the rejected loan applicant, not the data scientist or the auditor.</span>

## Trong cuốn sách - <span class="en">In the book</span>

- **[[goals-of-interpretability]] (Ch. 3)** — khả năng khắc phục xuất hiện dưới mục tiêu *biện minh cho mô hình và dự đoán*. Ví dụ của cuốn sách: nếu một mô hình từ chối đơn vay, việc khiếu nại sự từ chối đó đòi hỏi một lời biện minh nào đó về lý do đưa ra dự đoán. Không có khả năng diễn giải thì không có gì để khiếu nại.<br><span class="en">**[[goals-of-interpretability]] (Ch. 3)** — recourse appears under the goal *justify model and predictions*. The book's example: if a model rejects a loan application, contesting that rejection requires some justification of why the prediction was made. Without interpretability there is nothing to contest.</span>
- **[[counterfactual-explanations]] (Ch. 15)** — phương pháp phù hợp trực tiếp nhất với khả năng khắc phục. "Nếu bạn kiếm thêm €10,000 mỗi năm thì bạn sẽ được vay" là một con đường cụ thể, kiểm chứng được, và cuốn sách gọi lời giải thích phản thực là hữu ích cho việc biện minh "đặc biệt là khả năng khắc phục, vì chúng trung thực và đơn giản."<br><span class="en">**[[counterfactual-explanations]] (Ch. 15)** — the method most directly suited to recourse. "If you earned €10,000 more per year you would get the loan" is a concrete, checkable path, and the book calls counterfactuals useful for justification "especially recourse, since they are truthful and simple."</span>

## Điều gì khiến một lời giải thích hữu ích cho khả năng khắc phục - <span class="en">What makes an explanation useful for recourse</span>

Khả năng khắc phục đặt ra những ràng buộc cho lời giải thích mà các mục tiêu khác không có:<br><span class="en">Recourse puts constraints on an explanation that other goals don't:</span>

- **Chỉ các đặc trưng hành động được.** Ví dụ căn hộ ở Ch. 15: cho phép nuôi thú cưng hoặc cách nhiệt cửa sổ làm tăng giá thuê dự đoán và có thể thực hiện; thêm 15 m² cũng làm tăng nhưng không thực hiện được. Tuổi, các lần vỡ nợ trong quá khứ hay sắc tộc không phải là đòn bẩy. Các phương pháp phản thực xử lý điều này bằng cách cố định các đặc trưng bất biến hoặc giới hạn hướng thay đổi.<br><span class="en">**Actionable features only.** Ch. 15's apartment example: allowing pets or insulating windows raises the predicted rent and can be done; adding 15 m² also would but can't. Age, past defaults or ethnicity are not levers. Counterfactual methods handle this by fixing immutable features or restricting the direction of change.</span>
- **Ít thay đổi** — một danh sách ngắn các thay đổi ([[sparsity]]) là một kế hoạch; mô tả lại toàn bộ con người thì không.<br><span class="en">**Few changes** — a short list of changes ([[sparsity]]) is a plan; a full re-specification of the person is not.</span>
- **Thay đổi hợp lý** — hồ sơ được đề xuất nên là hồ sơ thực sự xuất hiện trong dữ liệu.<br><span class="en">**Plausible changes** — the suggested profile should be one that actually occurs in the data.</span>
- **Nhiều lựa chọn** — do [[rashomon-effect]], thường có nhiều lời giải thích phản thực hợp lệ; đưa ra vài lựa chọn giúp người đó chọn cái phù hợp với hoàn cảnh của mình.<br><span class="en">**Several options** — because of the [[rashomon-effect]], there are usually multiple valid counterfactuals; offering a few lets the person choose the one that fits their situation.</span>

Các phương pháp phân bổ ([[shap]], [[lime]]) và bảng xếp hạng toàn cục ([[permutation-feature-importance]]) trả lời câu hỏi "điều gì đã dẫn đến dự đoán này?" chứ không trả lời "tôi nên làm gì?" Một giá trị phân bổ lớn có thể nằm ở đặc trưng mà người đó không thay đổi được. [[anchors]] cho thông tin theo kiểu ảnh phản chiếu: những điều kiện nào giữ nguyên quyết định.<br><span class="en">Attribution methods ([[shap]], [[lime]]) and global rankings ([[permutation-feature-importance]]) answer "what drove this prediction?" but not "what should I do?" A large attribution can sit on a feature the person can't change. [[anchors]] gives the mirror-image information: which conditions keep the decision fixed.</span>

## Giới hạn - <span class="en">The limit</span>

Lời giải thích phản thực mô tả *mô hình*, không phải thế giới. Thay đổi đặc trưng ngoài đời thực chưa chắc làm thay đổi kết quả thực, và một lần cập nhật mô hình có thể vô hiệu hóa con đường đã hứa. Truyện ngắn "Trust Fall" trong [[story-time]] (Ch. 33) cho thấy thái cực ngược lại: một điểm số chi phối cuộc sống của một người mà không có lời giải thích nào và không có cách nào để khiếu nại.<br><span class="en">A counterfactual describes the *model*, not the world. Changing the real-world feature need not change the real outcome, and a model update can invalidate a promised path. The "Trust Fall" vignette in [[story-time]] (Ch. 33) shows the opposite extreme: a score that governs a person's life with no explanation and no way to contest it.</span>

## Liên quan - <span class="en">Related</span>

- [[goals-of-interpretability]]<br><span class="en">[[goals-of-interpretability]]</span>
- [[stakeholder]]<br><span class="en">[[stakeholder]]</span>
- [[counterfactual-explanations]]<br><span class="en">[[counterfactual-explanations]]</span>
- [[anchors]]<br><span class="en">[[anchors]]</span>
- [[rashomon-effect]]<br><span class="en">[[rashomon-effect]]</span>
- [[story-time]]<br><span class="en">[[story-time]]</span>
- [[counterfactuals-vs-anchors]]<br><span class="en">[[counterfactuals-vs-anchors]]</span>
