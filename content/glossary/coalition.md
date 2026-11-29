---
title: "Liên minh (Coalition)"
category: glossary
status: seed
tags: [glossary, game-theory]
updated: 2026-07-23
lang: vi
---

# Liên minh (Coalition) - <span class="en">Coalition</span>

Từ vựng lý thuyết trò chơi được vay mượn trực tiếp vào lĩnh vực phân bổ đặc trưng (feature attribution): một **liên minh** là bất kỳ tập con nào của các đặc trưng (trong bối cảnh lý thuyết trò chơi gốc là bất kỳ tập con nào của các *người chơi* (player)) được coi là "có mặt", còn mọi đặc trưng nằm ngoài tập con được coi là "vắng mặt". Với $M$ đặc trưng có $2^M$ liên minh khả dĩ, từ tập rỗng (không đặc trưng nào có mặt) đến tập đầy đủ (mọi đặc trưng đều có mặt).<br><span class="en">Game-theory vocabulary borrowed directly into feature attribution: a **coalition** is any subset of the features (in the original game-theoretic setting, any subset of *players*) treated as "present," with every feature outside the subset treated as "absent." For $M$ features there are $2^M$ possible coalitions, from the empty set (no features present) to the full set (all features present).</span>

Đóng vai trò trung tâm trong cách định nghĩa [[shapley-values]]: giá trị Shapley của một đặc trưng là trung bình **đóng góp biên** (marginal contribution) của nó — mức thay đổi của dự đoán (prediction) khi thêm đặc trưng đó vào — trên *mọi liên minh khả dĩ* của các đặc trưng khác, chứ không chỉ một liên minh. Các đặc trưng "vắng mặt" trong một liên minh không bị loại khỏi đầu vào của mô hình; chúng được mô phỏng bằng cách lấy mẫu các giá trị của một quan sát (instance) cho mượn (xem [[shapley-values]] để biết cơ chế chi tiết).<br><span class="en">Central to how [[shapley-values]] are defined: a feature's Shapley value averages its **marginal contribution** — how much the prediction changes when that feature is added — across *every possible coalition* of the other features, not just one. "Absent" features in a coalition aren't dropped from the model input; they're simulated by sampling a donor instance's values for them (see [[shapley-values]] for the mechanics).</span>

[[shap]] dùng lại cùng ý tưởng này dưới tên gọi **vector liên minh** (coalition vector) ($\mathbf{z}' \in \{0,1\}^M$, các "đặc trưng giản lược") — giá trị 1 nghĩa là có mặt, 0 nghĩa là vắng mặt — và xây dựng toàn bộ khung phân bổ cộng tính của nó trực tiếp trên nền tảng đó.<br><span class="en">[[shap]] reuses the same idea under the name **coalition vector** ($\mathbf{z}' \in \{0,1\}^M$, the "simplified features") — a 1 means present, a 0 means absent — and builds its entire additive-attribution framing directly on top of it.</span>

## Liên quan - <span class="en">Related</span>
