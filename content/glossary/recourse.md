---
title: "Khả năng khắc phục (Recourse)"
category: glossary
status: seed
tags: [glossary, actionability, counterfactual]
updated: 2026-07-23
lang: vi
---

# Khả năng khắc phục (Recourse) - <span class="en">Recourse</span>

Câu trả lời thực tiễn cho câu hỏi "tôi cần thay đổi điều gì để nhận được kết quả (outcome) khác?" — không chỉ là lời giải thích (explanation) về việc *vì sao* một quyết định được đưa ra, mà là một con đường có thể hành động để đi tới quyết định tốt hơn. Khả năng khắc phục là nhu cầu [[stakeholder]] riêng của **đối tượng chịu quyết định** (người mà dự đoán được đưa ra *về* họ, ví dụ một người nộp đơn vay bị từ chối), khác với nhu cầu của người tạo ra mô hình hay của kiểm toán viên.<br><span class="en">The practical answer to "what would I need to change to get a different outcome?" — not just an explanation of *why* a decision was made, but an actionable path to a better one. Recourse is the [[stakeholder]] need specific to the **decision subject** (the person the prediction was made *about*, e.g. a rejected loan applicant), as distinct from a model creator's or auditor's needs.</span>

Được giới thiệu trong [[goals-of-interpretability]] (Ch. 3) như một trong những mục tiêu cụ thể mà khả năng diễn giải (interpretability) có thể phục vụ. [[counterfactual-explanations]] là phương pháp được xây dựng trực tiếp nhất cho mục đích này: "thay đổi thu nhập của bạn thêm \$X và số thẻ tín dụng thêm \$Y" là khả năng khắc phục theo cách mà một bảng xếp hạng tầm quan trọng của đặc trưng (feature importance) (ví dụ [[shap]] hoặc [[permutation-feature-importance]]) không phải — các bảng xếp hạng tầm quan trọng giải thích hành vi tổng thể của mô hình, nhưng không cho một cá nhân biết phải *làm* gì. [[story-time]] (Ch. 33) kịch tính hoá điều xảy ra khi khả năng khắc phục được hứa hẹn nhưng thực ra không thể trao được — một hệ thống giải thích việc từ chối mà không đưa ra bất kỳ con đường thực sự nào để được chấp thuận.<br><span class="en">Introduced in [[goals-of-interpretability]] (Ch. 3) as one of the concrete goals interpretability can serve. [[counterfactual-explanations]] is the method most directly built for this: "change your income by \$X and your credit-card count by \$Y" is recourse in a way that a feature-importance ranking (e.g. [[shap]] or [[permutation-feature-importance]]) is not — importance rankings explain the model's overall behavior, but don't tell an individual what to *do*. [[story-time]] (Ch. 33) dramatizes what happens when recourse is promised but not actually deliverable — a system that explains a rejection without offering any real path to approval.</span>

## Liên quan - <span class="en">Related</span>
