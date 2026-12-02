---
title: "Hiệu ứng Rashomon"
category: glossary
chapter: 4, 15, 32
status: fleshed-out
tags: [glossary, model-multiplicity, evaluation]
updated: 2026-12-02
lang: vi
---

# Hiệu ứng Rashomon - <span class="en">Rashomon Effect</span>

Nguồn: Ch. 4, 15, 32 của sách ([raw Ch. 4](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch04), [raw Ch. 15](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch15), [raw Ch. 32](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch32))<br><span class="en">Source: Ch. 4, 15, 32 of the book ([raw Ch. 4](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch04), [raw Ch. 15](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch15), [raw Ch. 32](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch32))</span>

Được đặt theo tên bộ phim năm 1950 của Kurosawa, trong đó bốn người kể những phiên bản không tương thích về cùng một vụ án mạng, mỗi phiên bản đều giải thích sự việc tốt như nhau. Trong ML, hiệu ứng này có hai dạng:<br><span class="en">Named after Kurosawa's 1950 film, in which four people tell incompatible versions of the same murder, each explaining the events equally well. In ML the effect has two forms:</span>

1. **Giữa các mô hình** — nhiều mô hình đạt hiệu năng dự đoán gần như nhau trong khi dựa vào các đặc trưng hoặc quan hệ khác nhau ("tập Rashomon"). Chỉ riêng hiệu năng không chọn ra được một câu chuyện đúng duy nhất.<br><span class="en">**Across models** — many models reach near-identical predictive performance while relying on different features or relationships (the "Rashomon set"). Performance alone does not pick out one true story.</span>
2. **Giữa các lời giải thích của cùng một mô hình** — một dự đoán có thể có nhiều lời giải thích hợp lệ như nhau nhưng mâu thuẫn với nhau.<br><span class="en">**Across explanations of one model** — a single prediction can admit several equally valid explanations that contradict each other.</span>

## Nơi cuốn sách sử dụng khái niệm - <span class="en">Where the book uses it</span>

- **[[methods-overview]] (Ch. 4)** — được nêu như một giới hạn về những gì mô hình diễn giải được cho biết về *dữ liệu*. Diễn giải mô hình thay cho thế giới là giả định rằng cấu trúc mô hình phản ánh thế giới; nếu tồn tại một mô hình tốt ngang bằng với cấu trúc khác, giả định đó khó bảo vệ. Sự mơ hồ nằm ở khâu chọn mô hình, nên không phương pháp giải thích nào loại bỏ được nó.<br><span class="en">**[[methods-overview]] (Ch. 4)** — raised as a limit on what interpretable models tell you about the *data*. Interpreting a model in place of the world assumes the model's structure reflects the world; if an equally good model with a different structure exists, that assumption is hard to defend. The ambiguity sits in model selection, so no explanation method can remove it.</span>
- **[[counterfactual-explanations]] (Ch. 15)** — dạng theo từng quan sát. Với một người nộp đơn bị từ chối, thường có nhiều thay đổi tối thiểu làm lật quyết định, mỗi thay đổi là một "câu chuyện" hợp lệ. Cuốn sách coi đây vừa là hạn chế (trong 23 lời giải thích phản thực thì báo cáo cái nào?) vừa là ưu điểm (mỗi người có thể chọn thay đổi khả thi với mình — xem [[recourse]]).<br><span class="en">**[[counterfactual-explanations]] (Ch. 15)** — the per-instance form. For one rejected applicant there are usually many minimal changes that flip the decision, each a valid "story". The book treats this both as a limitation (which of the 23 counterfactuals do you report?) and as a feature (people can pick the change that is actionable for them — see [[recourse]]).</span>
- **[[evaluation]] (Ch. 32)** — xuất hiện dưới thuộc tính **nhất quán** (consistency): lời giải thích khác nhau bao nhiêu giữa các mô hình được huấn luyện cho cùng một bài toán và cho dự đoán tương tự nhau? Molnar gọi thuộc tính này là "khó nhằn", vì hai mô hình có thể dùng các đặc trưng khác nhau một cách chính đáng. Khi đó, tính nhất quán thấp có thể phản ánh một tập Rashomon thực sự, chứ không phải một phương pháp giải thích tồi.<br><span class="en">**[[evaluation]] (Ch. 32)** — appears under **consistency**: how much do explanations differ between models trained on the same task that make similar predictions? Molnar calls the property "tricky", because two models may legitimately use different features. Low consistency can then reflect a true Rashomon set, not a bad explanation method.</span>

## Hệ quả thực tiễn - <span class="en">Practical consequences</span>

- Giải thích một mô hình là giải thích *mô hình đó*. Trước khi coi một bảng xếp hạng tầm quan trọng của đặc trưng là sự thật về thế giới, hãy kiểm tra xem các mô hình thay thế có sai số tương tự có xếp hạng đặc trưng khác đi không. (Ngoài phạm vi sách: Fisher, Rudin & Dominici, với khái niệm "model reliance" tổng quát hóa [[permutation-feature-importance]], mở rộng nó thành khoảng giá trị mức độ phụ thuộc trên cả một tập các mô hình hoạt động tốt, chính vì lý do này.)<br><span class="en">Explaining one model explains *that model*. Before reading a feature-importance ranking as a fact about the world, check whether alternative models with similar error rank features differently. (Outside the book: Fisher, Rudin & Dominici, whose "model reliance" generalizes [[permutation-feature-importance]], extend it to the range of reliance over a whole set of well-performing models for exactly this reason.)</span>
- Đặc trưng tương quan là nguyên nhân thường gặp: nếu hai đặc trưng mang cùng một thông tin, các mô hình khác nhau (hoặc các seed ngẫu nhiên khác nhau) có thể chia công trạng giữa chúng một cách tùy ý.<br><span class="en">Correlated features are a common cause: if two features carry the same information, different models (or different random seeds) can split the credit between them arbitrarily.</span>
- Với lời giải thích phản thực, việc báo cáo một tập nhỏ và đa dạng (như các phương pháp đa mục tiêu làm) là một cách đáp ứng với hiệu ứng này, chứ không phải một cách lách.<br><span class="en">For counterfactuals, reporting a small, diverse set (as multi-objective methods do) is a response to the effect, not a workaround.</span>

## Liên quan - <span class="en">Related</span>

- [[methods-overview]]<br><span class="en">[[methods-overview]]</span>
- [[evaluation]]<br><span class="en">[[evaluation]]</span>
- [[counterfactual-explanations]]<br><span class="en">[[counterfactual-explanations]]</span>
- [[recourse]]<br><span class="en">[[recourse]]</span>
- [[permutation-feature-importance]]<br><span class="en">[[permutation-feature-importance]]</span>
- [[counterfactuals-vs-anchors]]<br><span class="en">[[counterfactuals-vs-anchors]]</span>
