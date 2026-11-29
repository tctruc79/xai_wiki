---
title: "Hiệu ứng Rashomon"
category: glossary
status: seed
tags: [glossary, model-multiplicity, evaluation]
updated: 2026-07-23
lang: vi
---

# Hiệu ứng Rashomon - <span class="en">Rashomon Effect</span>

Đặt theo tên bộ phim năm 1950 của Kurosawa (bốn lời kể không tương thích của các nhân chứng về cùng một sự kiện): khi nhiều mô hình đạt hiệu năng dự đoán gần như giống hệt nhau nhưng lại bất đồng — đôi khi rất gay gắt — về việc *những* đặc trưng (feature) *nào* đã dẫn dắt các dự đoán (prediction) đó, hoặc về thay đổi phản thực (counterfactual) "đúng" là gì. Chỉ riêng hiệu năng của mô hình không xác định được một lời giải thích (explanation) duy nhất; có thể tồn tại cả một "tập Rashomon" gồm những mô hình tốt ngang nhau nhưng lập luận khác nhau.<br><span class="en">Named after Kurosawa's 1950 film (four incompatible eyewitness accounts of the same event): when multiple models achieve near-identical predictive performance but disagree — sometimes sharply — on *which* features drove those predictions, or on what the "right" counterfactual change would be. Model performance alone doesn't pin down a unique explanation; there can be a whole "Rashomon set" of equally-good, differently-reasoned models.</span>

Được giới thiệu trong [[methods-overview]] (Ch. 4) như một giới hạn mang tính cấu trúc đối với chính khả năng diễn giải (interpretability) — không phương pháp giải thích đơn lẻ nào có thể giải quyết nó, vì sự mơ hồ nằm ở *quá trình lựa chọn mô hình*, chứ không nằm ở lời giải thích của bất kỳ mô hình nào. Hai nơi cụ thể nó gây vấn đề:<br><span class="en">Introduced in [[methods-overview]] (Ch. 4) as a structural limit on interpretability itself — no single explanation method can resolve it, because the ambiguity lives in the *model selection process*, not in any one model's explanation. Two concrete places it bites:</span>

- **[[counterfactual-explanations]]**: với cùng một quan sát (instance), những thay đổi tối thiểu rất khác nhau đều có thể lật ngược dự đoán (ví dụ: trả hết nợ một thẻ tín dụng *hoặc* chuyển đến thành phố khác) — hiệu ứng Rashomon áp dụng cho các lời giải thích của một mô hình đơn lẻ, chứ không chỉ giữa các mô hình.<br><span class="en">**[[counterfactual-explanations]]**: for the same instance, wildly different minimal changes can flip the prediction (e.g. pay off a credit card *or* relocate cities) — the Rashomon effect applied to explanations of a single model, not just across models.</span>
- **[[evaluation]]** (Ch. 32) quay lại vấn đề này dưới dạng câu hỏi về **tính nhất quán** khi chấm điểm các phương pháp giải thích: nếu bạn thậm chí không thể có được những lời giải thích nhất quán từ các mô hình tốt ngang nhau, thì "nhất quán" có nghĩa gì đối với một phương pháp giải thích đơn lẻ?<br><span class="en">**[[evaluation]]** (Ch. 32) revisits it as a **consistency** question when scoring explanation methods: if you can't even get consistent explanations from equally-good models, what does "consistent" mean for a single explanation method?</span>

## Liên quan - <span class="en">Related</span>
