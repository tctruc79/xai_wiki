---
title: "xAI Wiki — Interpretable Machine Learning"
aliases: ["overview"]
lang: vi
---

Danh mục mọi trang trong `wiki/`. Được cập nhật sau mỗi lần nạp nội dung (ingest) và mỗi truy vấn được lưu lại. Xem CLAUDE.md để biết các quy ước, log.md để xem dòng thời gian.<br><span class="en">Catalog of every page in `wiki/`. Updated on every ingest and every filed query. See CLAUDE.md for conventions, log.md for the timeline.</span>

**Độ bao phủ: đã nạp 34 / 34 chương nội dung** (Ch. 1-34), cùng Phụ lục A & B (bảng thuật ngữ). Cố ý bỏ qua: Ch. 35 Bản dịch, Ch. 36 Trích dẫn cuốn sách, Ch. 37 Lời cảm ơn (siêu dữ liệu, không có nội dung), và Phụ lục C (các gói R) / D (Tài liệu tham khảo) (công cụ/thư mục tài liệu, không mang tính khái niệm) — xem CLAUDE.md §2.<br><span class="en">**Coverage: 34 / 34 content chapters ingested** (Ch. 1-34), plus Appendix A & B (glossary). Skipped by design: Ch. 35 Translations, Ch. 36 Citing this Book, Ch. 37 Acknowledgments (metadata, no content), and Appendix C (R packages) / D (References) (tooling/bibliography, not conceptual) — see CLAUDE.md §2.</span>

**Độ sâu: cả 34 trang chương đều ở trạng thái `status: fleshed-out`** (được đào sâu ngày 2026-07-23 — đầy đủ cơ chế, ví dụ minh hoạ và danh sách điểm mạnh/hạn chế hoàn chỉnh, không chỉ là tóm tắt tiêu đề; tổng cộng ~58.000 từ trên `wiki/`, so với ~102.000 từ trong nguồn `raw/book/` gốc — giữ lại khoảng 57% sau lượt đào sâu, tăng từ ~22% ở lần nạp ban đầu). 9 trang thuật ngữ vẫn cố ý là các mục tra cứu ngắn (`status: seed` là đúng với chúng — một mục thuật ngữ không cần phải là một bài luận).<br><span class="en">**Depth: all 34 chapter pages are `status: fleshed-out`** (deepened 2026-07-23 — full mechanics, worked examples, and complete strengths/weaknesses lists, not just headline summaries; ~58,000 words total across `wiki/`, vs. ~102,000 words in the underlying `raw/book/` source — roughly 57% retained after the deepen pass, up from ~22% at initial ingest). The 9 glossary pages remain intentionally short reference entries (`status: seed` is correct for those — a glossary entry isn't supposed to be an essay).</span>

---<br><span class="en">---</span>

## Khái niệm - <span class="en">Concepts</span>

- [[introduction|Giới thiệu]] — Clever Hans là lý do vì sao hiệu năng ≠ khả năng diễn giải (interpretability); đặt nền cho sự phân chia khái niệm/phương pháp của cuốn sách (và của wiki này). *(Ch. 1)*<br><span class="en">[[introduction|Introduction]] — Clever Hans as the reason performance ≠ interpretability; sets up the book's (and this wiki's) concepts/methods split. *(Ch. 1)*</span>
- [[interpretability|Khả năng diễn giải]] — định nghĩa khả năng diễn giải so với khả năng giải thích (explainability); sáu động lực khiến nó quan trọng; bảy tính chất của một lời giải thích (explanation) thân thiện với con người. *(Ch. 2)*<br><span class="en">[[interpretability|Interpretability]] — defines interpretability vs. explainability; six drivers of why it matters; seven properties of a human-friendly explanation. *(Ch. 2)*</span>
- [[goals-of-interpretability|Mục tiêu của khả năng diễn giải]] — ba mục tiêu (cải thiện/biện minh/khám phá) như một bộ lọc để chọn phương pháp. *(Ch. 3)*<br><span class="en">[[goals-of-interpretability|Goals of Interpretability]] — the three goals (improve/justify/discover) as a filter for picking a method. *(Ch. 3)*</span>
- [[methods-overview|Tổng quan các phương pháp]] — phân loại diễn giải được ngay từ thiết kế so với hậu kiểm (post-hoc) so với độc lập với mô hình (model-agnostic) (cục bộ/toàn cục); nguyên tắc SIPA; hiệu ứng Rashomon. *(Ch. 4)*<br><span class="en">[[methods-overview|Methods Overview]] — by-design vs. post-hoc vs. model-agnostic (local/global) taxonomy; SIPA principle; Rashomon effect. *(Ch. 4)*</span>
- [[data-and-models|Dữ liệu và mô hình]] — các ví dụ xuyên suốt (thuê xe đạp, chim cánh cụt); kiểm tra tương quan (correlation) trước khi diễn giải; nghịch lý Simpson. *(Ch. 5)*<br><span class="en">[[data-and-models|Data and Models]] — running examples (bike rental, penguins); correlation-check-before-interpreting; Simpson's paradox. *(Ch. 5)*</span>
- [[evaluation|Đánh giá các phương pháp diễn giải]] — ba cấp độ đánh giá (ứng dụng/con người/chức năng); liên hệ ngược về các tính chất của lời giải thích ở Ch. 2. *(Ch. 32)*<br><span class="en">[[evaluation|Evaluation of Interpretability Methods]] — three evaluation levels (application/human/function); ties back to Ch. 2's explanation properties. *(Ch. 32)*</span>
- [[story-time|Giờ kể chuyện]] — những mẩu truyện hư cấu kịch tính hoá các chủ đề an toàn/gỡ lỗi, khả năng khắc phục (recourse)/biện minh, và đặc tả sai. *(Ch. 33)*<br><span class="en">[[story-time|Story Time]] — fictional vignettes dramatizing safety/debugging, recourse/justification, and misspecification themes. *(Ch. 33)*</span>
- [[future-of-interpretability|Tương lai của khả năng diễn giải]] — các dự đoán: sự thống trị của phương pháp độc lập với mô hình, khả năng diễn giải được tự động hoá. *(Ch. 34)*<br><span class="en">[[future-of-interpretability|The Future of Interpretability]] — predictions: model-agnostic dominance, automated interpretability. *(Ch. 34)*</span>

## Phương pháp - <span class="en">Methods</span>

### Mô hình diễn giải được (Ch. 6–11) - <span class="en">Interpretable Models (Ch. 6–11)</span>

### Phương pháp cục bộ độc lập với mô hình (Ch. 12–18) - <span class="en">Local Model-Agnostic Methods (Ch. 12–18)</span>

### Phương pháp toàn cục độc lập với mô hình (Ch. 19–26) - <span class="en">Global Model-Agnostic Methods (Ch. 19–26)</span>

### Diễn giải mạng nơ-ron (Ch. 27–31) - <span class="en">Neural Network Interpretation (Ch. 27–31)</span>

## Thuật ngữ - <span class="en">Glossary</span>

## So sánh - <span class="en">Comparisons</span>

## Tổng hợp - <span class="en">Synthesis</span>

- [[method-map|Bản đồ phương pháp]] — cả 26 phương pháp (Ch. 6–31) trên cùng một hệ trục: bảng tổng, sơ đồ phả hệ, tra cứu câu hỏi→phương pháp, các kiểu thất bại chung, các dạng đầu ra. *(tổng hợp từ Ch. 3, 4, 6–31)*<br><span class="en">[[method-map|Method Map]] — all 26 methods (Ch. 6–31) on one set of axes: master table, lineage diagram, question→method lookup, shared failure modes, output shapes. *(synthesis of Ch. 3, 4, 6–31)*</span>

---<br><span class="en">---</span>

## Các thuật ngữ ứng viên (được đánh dấu trong các lượt nạp/đào sâu, chưa tách thành trang riêng) - <span class="en">Glossary term candidates (flagged during ingest/deepen passes, not yet split into pages)</span>

Xuất hiện qua các lượt nạp và đào sâu ngày 2026-07-23 như những thuật ngữ lặp lại trên nhiều trang và có thể xứng đáng có mục thuật ngữ riêng sau này (giống như [[fidelity]], [[black-box]], [[sparsity]], [[shapley-axioms]], [[rashomon-effect]], [[stakeholder]], [[recourse]] và [[coalition]] đã được tách — 8 thuật ngữ đó đã vượt ngưỡng nâng cấp là "được tham chiếu trên 3+ trang, và chưa là chủ đề riêng của một trang nào trong số đó"). Mỗi thuật ngữ còn lại dưới đây hoặc chỉ nằm trong 1-2 trang, hoặc *chính là* chủ đề riêng của trang duy nhất dùng nó nhiều (ví dụ thống kê H chính là [[feature-interaction]]) — nên chưa được tách riêng:<br><span class="en">Surfaced across the 2026-07-23 ingest and deepen passes as terms that recur across multiple pages and might deserve their own glossary entry later (the way [[fidelity]], [[black-box]], [[sparsity]], [[shapley-axioms]], [[rashomon-effect]], [[stakeholder]], [[recourse]], and [[coalition]] already were — those 8 cleared the promotion bar of "referenced across 3+ pages, not already the dedicated subject of one of them"). Each remaining term below either lives in only 1-2 pages, or *is* the dedicated subject of the one page that uses it heavily (e.g. H-statistic is [[feature-interaction]] itself) — so it wasn't split out separately:</span>

*Lý thuyết về lời giải thích*: nguyên tắc SIPA, đặc tả sai (misspecification), bộ dự đoán Clever Hans, nghịch lý Simpson.<br><span class="en">*Explanation theory*: SIPA principle, misspecification, Clever Hans predictor, Simpson's paradox.</span>

*Lý thuyết phương pháp cục bộ/toàn cục*: độ trung thực cục bộ (local fidelity) (thay vào đó xem [[fidelity]] — cùng khái niệm, không đủ khác biệt để tách), độ bao phủ/độ chính xác (coverage/precision) (neo (anchor)), bài toán máy đánh bạc nhiều tay (multi-armed bandit), phân phối biên so với phân phối có điều kiện (marginal vs. conditional distribution), ANOVA hàm (functional ANOVA) (chủ đề của [[functional-decomposition]]), độ sai khác trung bình cực đại (maximum mean discrepancy) / MMD (chủ đề của [[prototypes-and-criticisms]]), hàm nhân chứng (witness function), lấy mẫu đối ngẫu (antithetic sampling).<br><span class="en">*Local/global method theory*: local fidelity (see [[fidelity]] instead — same concept, not distinct enough to split), coverage/precision (anchors), multi-armed bandit, marginal vs. conditional distribution, functional ANOVA (subject of [[functional-decomposition]]), maximum mean discrepancy / MMD (subject of [[prototypes-and-criticisms]]), witness function, antithetic sampling.</span>

*Mô hình diễn giải được*: mô hình cộng tính (additive model), tỷ số odds (odds ratio) / log odds, hàm liên kết (link function) (chủ đề của [[glm-gam]]), độ hỗ trợ (support) (được trình bày ngay trong [[decision-rules]]/[[rulefit]]).<br><span class="en">*Interpretable models*: additive model, odds ratio / log-odds, link function (subject of [[glm-gam]]), support (covered inline in [[decision-rules]]/[[rulefit]]).</span>

*Phương pháp mạng nơ-ron*: cực đại hoá kích hoạt (activation maximization), mổ xẻ mạng (network dissection), kiểm tra tính hợp lý (sanity checks) — chủ đề của [[saliency-maps]], vector kích hoạt khái niệm (concept activation vector) / TCAV (chủ đề của [[detecting-concepts]]), hàm ảnh hưởng (influence function) (chủ đề của [[influential-instances]]), khoảng cách Cook (Cook's distance) / DFBETA, phương pháp dấu gradient nhanh (fast gradient sign method), tách rời biểu diễn (disentanglement).<br><span class="en">*Neural network methods*: activation maximization, network dissection, sanity checks — subject of [[saliency-maps]], concept activation vector / TCAV (subject of [[detecting-concepts]]), influence function (subject of [[influential-instances]]), Cook's distance / DFBETA, fast gradient sign method, disentanglement.</span>
