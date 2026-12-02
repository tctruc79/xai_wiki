---
title: "Bên liên quan (Stakeholder)"
category: glossary
chapter: 3, 4
status: fleshed-out
tags: [glossary, motivation, audience]
updated: 2026-12-02
lang: vi
---

# Bên liên quan (Stakeholder) - <span class="en">Stakeholder</span>

Nguồn: Ch. 3 của sách ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch03)), có nhắc đến trong Ch. 4 ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch04))<br><span class="en">Source: Ch. 3 of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch03)), with a mention in Ch. 4 ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch04))</span>

Những người xung quanh một hệ thống ML muốn có lời biện minh nào đó cho mô hình hoặc dự đoán của nó. Các bên liên quan (stakeholder) khác nhau nhìn cùng một dự đoán và đặt những câu hỏi "tại sao" khác nhau, nên "một lời giải thích tốt" không phải là một mục tiêu cố định.<br><span class="en">The people around an ML system who want some justification of the model or its predictions. Different stakeholders look at the same prediction and ask different "why" questions, so "a good explanation" is not one fixed target.</span>

## Hệ phân loại (Tomsett et al. 2018, được dẫn ở Ch. 3) - <span class="en">The typology (Tomsett et al. 2018, cited in Ch. 3)</span>

| Vai trò<br><span class="en">Role</span> | Là ai<br><span class="en">Who</span> | Câu hỏi điển hình<br><span class="en">Typical question</span> |
|---|---|---|
| **Người tạo (Creators)**<br><span class="en">**Creators**</span> | xây dựng hệ thống, huấn luyện mô hình<br><span class="en">build the system, train the model</span> | Mô hình có đúng không? Nó sai ở đâu?<br><span class="en">Is the model right? Where does it fail?</span> |
| **Người vận hành (Operators)**<br><span class="en">**Operators**</span> | tương tác trực tiếp với hệ thống<br><span class="en">interact with the system directly</span> | Tôi có thể tin vào đầu ra này không?<br><span class="en">Can I rely on this output?</span> |
| **Người thực thi (Executors)**<br><span class="en">**Executors**</span> | ra quyết định dựa trên đầu ra<br><span class="en">make decisions based on the outputs</span> | Vì sao lại là dự báo này, và chắc chắn đến đâu?<br><span class="en">Why this forecast, and how sure is it?</span> |
| **Người chịu quyết định (Decision subjects)**<br><span class="en">**Decision subjects**</span> | bị ảnh hưởng bởi các quyết định<br><span class="en">are affected by the decisions</span> | Vì sao lại là tôi, và tôi có thể thay đổi gì?<br><span class="en">Why me, and what can I change?</span> |
| **Kiểm toán viên (Auditors)**<br><span class="en">**Auditors**</span> | kiểm toán và điều tra hệ thống<br><span class="en">audit and investigate the system</span> | Nó có tuân thủ quy định, công bằng, an toàn không?<br><span class="en">Is it compliant, fair, safe?</span> |
| **Chủ thể dữ liệu (Data subjects)**<br><span class="en">**Data subjects**</span> | những người có dữ liệu được dùng để huấn luyện mô hình<br><span class="en">people whose data the model is trained on</span> | Dữ liệu của tôi được dùng như thế nào?<br><span class="en">How is my data used?</span> |

Các câu hỏi ở cột cuối là minh họa của wiki này, không phải danh sách từ cuốn sách.<br><span class="en">The questions in the last column are this wiki's illustration, not a list from the book.</span>

Ví dụ của chính cuốn sách đến từ một cuộc thi dự báo nguồn cung nước: sản phẩm bàn giao gồm các báo cáo giải thích dự báo cho các nhà thủy văn và quan chức — **người thực thi** — những người cần tin tưởng và hành động dựa trên các con số.<br><span class="en">The book's own example comes from a water-supply forecasting competition: the deliverable included reports explaining the forecasts to hydrologists and officials — **executors** — who needed to trust and act on the numbers.</span>

## Vì sao điều này quan trọng khi chọn phương pháp - <span class="en">Why it matters for method choice</span>

- [[goals-of-interpretability]] (Ch. 3) đặt các bên liên quan dưới mục tiêu *biện minh cho mô hình và dự đoán*, bên cạnh hai mục tiêu còn lại (cải thiện mô hình, khám phá hiểu biết). Trong thực tế, người tạo thường nghiêng về cải thiện mô hình, còn người thực thi và người chịu quyết định chủ yếu cần sự biện minh.<br><span class="en">[[goals-of-interpretability]] (Ch. 3) places stakeholders under the goal *justify model and predictions*, next to the other two goals (improve the model, discover insights). In practice creators lean toward improving the model, while executors and decision subjects mostly need justification.</span>
- [[methods-overview]] (Ch. 4) lưu ý rằng các phương pháp toàn cục cho các bên liên quan bức tranh khái quát (đặc trưng nào quan trọng), còn các phương pháp cục bộ và mô hình diễn giải được thì biện minh cho từng dự đoán riêng lẻ.<br><span class="en">[[methods-overview]] (Ch. 4) notes that global methods give stakeholders the broad strokes (which features matter), while local methods and interpretable models justify individual predictions.</span>
- Nhu cầu của người chịu quyết định là [[recourse]], dẫn đến [[counterfactual-explanations]]; nhu cầu gỡ lỗi của người tạo dẫn đến các công cụ toàn cục như [[permutation-feature-importance]] hoặc [[partial-dependence-plot]]; kiểm toán viên có thể cần cả hai.<br><span class="en">A decision subject's need is [[recourse]], which points to [[counterfactual-explanations]]; a creator's debugging need points to global tools like [[permutation-feature-importance]] or [[partial-dependence-plot]]; an auditor may need both.</span>
- [[interpretability]] (Ch. 2) bổ sung rằng lời giải thích mang tính xã hội: điều gì được coi là thỏa đáng phụ thuộc vào kiến thức sẵn có của người nghe.<br><span class="en">[[interpretability]] (Ch. 2) adds that explanations are social: what counts as satisfying depends on the audience's prior knowledge.</span>

[[story-time]] (Ch. 33) kịch tính hóa cái giá của việc bỏ qua điều này: trong "Trust Fall", người bị hệ thống chấm điểm là một người chịu quyết định không có lời giải thích nào và cũng không có khả năng khắc phục nào.<br><span class="en">[[story-time]] (Ch. 33) dramatizes the cost of ignoring this: in "Trust Fall", the person scored by the system is a decision subject with no explanation and no recourse at all.</span>

## Liên quan - <span class="en">Related</span>

- [[goals-of-interpretability]]<br><span class="en">[[goals-of-interpretability]]</span>
- [[interpretability]]<br><span class="en">[[interpretability]]</span>
- [[methods-overview]]<br><span class="en">[[methods-overview]]</span>
- [[recourse]]<br><span class="en">[[recourse]]</span>
- [[story-time]]<br><span class="en">[[story-time]]</span>
- [[method-map]] — tra cứu câu hỏi → phương pháp<br><span class="en">[[method-map]] — question → method lookup</span>
