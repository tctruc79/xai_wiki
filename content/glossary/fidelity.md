---
title: "Độ trung thực (Fidelity)"
category: glossary
chapter: 2
status: seed
tags: [evaluation, explanation-theory]
updated: 2026-07-23
lang: vi
---

# Độ trung thực (Fidelity) - <span class="en">Fidelity</span>

Mức độ mà một lời giải thích (explanation) phản ánh trung thực hành vi thực tế của mô hình mà nó giải thích — tức là, lời giải thích đó có khái quát hóa đúng cho các quan sát (instance) tương tự khác hay không, chứ không chỉ cho quan sát mà nó được tạo ra.<br><span class="en">How truthfully an explanation reflects the actual behavior of the model it's explaining — i.e., does the explanation generalize correctly to other, similar instances, not just the one it was generated for.</span>

Được giới thiệu trong [[interpretability]] (Chương 2) như là phiên bản hình thức trong học máy của "tính chân thực" trong lời giải thích của con người. Đáng chú ý, Molnar nhấn mạnh rằng con người không coi trọng độ trung thực bằng tính chọn lọc, tính tương phản và sự phù hợp về mặt xã hội — với con người, một lời giải thích tốt không nhất thiết phải là lời giải thích trung thực nhất. Sự giằng co này xuất hiện trở lại mỗi khi một phương pháp mô hình thay thế (surrogate) cục bộ (ví dụ LIME) đánh đổi độ trung thực lấy sự đơn giản.<br><span class="en">Introduced in [[interpretability]] (Ch. 2) as the ML-formal counterpart to "truthfulness" in human explanations. Notably, Molnar highlights that humans don't weight fidelity as heavily as they weight selectivity, contrastiveness, and social fit — a good explanation, to a human, doesn't have to be the most faithful one. This tension resurfaces whenever a local surrogate method (e.g. LIME) trades off fidelity against simplicity.</span>

## Liên quan - <span class="en">Related</span>
