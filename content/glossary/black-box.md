---
title: "Mô hình hộp đen"
category: glossary
chapter: A
status: seed
tags: [glossary, model-agnostic, terminology]
updated: 2026-07-23
lang: vi
---

# Mô hình hộp đen - <span class="en">Black Box Model</span>

Một mô hình có cơ chế bên trong không thể hiểu được chỉ bằng cách xem xét các tham số của nó — điển hình là các mạng nơ-ron (neural network) và các mô hình kết hợp lớn, nơi số lượng khổng lồ và sự tương tác (interaction) giữa các tham số vượt quá khả năng mô phỏng trong đầu của con người. Đối lập là **hộp trắng** (white box) / "mô hình diễn giải được", nơi cơ chế bên trong có thể được đọc trực tiếp (xem [[interpretability]]).<br><span class="en">A model whose internal mechanism can't be understood just by inspecting its parameters — typical of neural networks and large ensembles, where the sheer number and interaction of parameters exceeds what a human can mentally simulate. The opposite is a **white box** / "interpretable model," where the internals are directly readable (see [[interpretability]]).</span>

Được tách ra khỏi [[ml-terms]] (Phụ lục A) thành trang riêng vì đây là giả định gánh vác cả một nhánh của cuốn sách: **các phương pháp giải thích độc lập với mô hình (model-agnostic) được thiết kế một cách tường minh để coi *bất kỳ* mô hình nào cũng là hộp đen (black box)**, dù về mặt kỹ thuật nó có phải hay không. Đây là lý do các phương pháp như [[lime]], [[shap]], [[partial-dependence-plot]] và [[permutation-feature-importance]] chỉ truy vấn đầu vào/đầu ra của mô hình và không bao giờ đụng đến cơ chế bên trong — đó là điều khiến chúng có thể dùng được cho mọi loại mô hình, và cũng là hạn chế cốt lõi của chúng (chúng không thể khai thác cấu trúc mà một mô hình *có* để lộ, như cách đọc trực tiếp một hệ số (coefficient) của [[linear-regression]]).<br><span class="en">Promoted out of [[ml-terms]] (Appendix A) into its own page because it's the load-bearing assumption behind an entire branch of the book: **model-agnostic explanation methods are explicitly designed to treat *any* model as a black box**, whether or not it technically is one. This is why methods like [[lime]], [[shap]], [[partial-dependence-plot]], and [[permutation-feature-importance]] only ever query a model's inputs/outputs and never its internals — that's what makes them portable across model types, and it's also their core limitation (they can't exploit structure a model *does* expose, the way reading a [[linear-regression]] coefficient directly can).</span>

[[surrogate-models]] đẩy cách nhìn hộp đen đi xa nhất: nó xấp xỉ hành vi đầu vào-đầu ra của hộp đen bằng một phiên bản thay thế hộp trắng đơn giản hơn — đánh đổi [[fidelity]] lấy khả năng diễn giải (interpretability) thay vì mở chiếc hộp ra.<br><span class="en">[[surrogate-models]] takes the black-box framing furthest: it approximates the black box's input-output behavior with a simpler, white-box stand-in — trading [[fidelity]] for interpretability rather than opening the box at all.</span>

## Liên quan - <span class="en">Related</span>
