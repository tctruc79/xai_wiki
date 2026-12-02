---
title: "Mô hình hộp đen"
category: glossary
chapter: A
status: fleshed-out
tags: [glossary, model-agnostic, terminology]
updated: 2026-12-02
lang: vi
---

# Mô hình hộp đen - <span class="en">Black Box Model</span>

Nguồn: Phụ lục A của sách ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ)), được dùng xuyên suốt Ch. 1–34<br><span class="en">Source: Appendix A of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ)), used throughout Ch. 1–34</span>

Mô hình mà cơ chế bên trong không thể hiểu được chỉ bằng cách xem xét các tham số của nó — điển hình là mạng nơ-ron và các mô hình tổ hợp (ensemble) lớn, nơi số lượng và sự tương tác của các tham số vượt quá khả năng mô phỏng trong đầu của con người. Đối lập là **hộp trắng** (white box), mà cuốn sách gọi đơn giản là *mô hình diễn giải được*: mô hình có tham số đọc được trực tiếp (xem [[interpretability]]).<br><span class="en">A model whose internal mechanism can't be understood just by inspecting its parameters — typical of neural networks and large ensembles, where the sheer number and interaction of parameters exceeds what a human can mentally simulate. The opposite is a **white box**, which the book simply calls an *interpretable model*: a model whose parameters can be read directly (see [[interpretability]]).</span>

## Vì sao thuật ngữ này mang nhiều sức nặng đến vậy - <span class="en">Why the term carries so much weight</span>

Phụ lục A thêm một câu định nghĩa cả một nhánh của cuốn sách: **các phương pháp độc lập với mô hình coi mô hình học máy là hộp đen, kể cả khi chúng không phải.** Vì vậy "hộp đen" ít là một thuộc tính của mô hình mà nhiều hơn là một *lập trường* của phương pháp giải thích — phương pháp chỉ đưa đầu vào vào và đọc dự đoán ra. Đó là lý do [[lime]], [[shap]], [[partial-dependence-plot]] và [[permutation-feature-importance]] áp dụng được cho mọi mô hình, và cũng là lý do chúng không khai thác được cấu trúc mà mô hình có bộc lộ, như cách đọc trực tiếp một hệ số của [[linear-regression]].<br><span class="en">Appendix A adds one sentence that defines a whole branch of the book: **model-agnostic methods treat machine learning models as black boxes, even if they are not.** "Black box" is therefore less a property of the model than a *stance* taken by the explanation method — the method only feeds inputs in and reads predictions out. This is why [[lime]], [[shap]], [[partial-dependence-plot]] and [[permutation-feature-importance]] work on any model, and also why they can't exploit structure a model does expose, the way reading a [[linear-regression]] coefficient directly can.</span>

Lập trường này có ba hệ quả lặp lại qua các chương:<br><span class="en">The stance has three consequences that recur across chapters:</span>

- **Tính khả chuyển** — một phương pháp, mọi mô hình, mọi thư viện. Cùng một định dạng lời giải thích có thể được dùng lại khi mô hình bên dưới bị thay đổi ([[methods-overview]], Ch. 4).<br><span class="en">**Portability** — one method, any model, any library. The same explanation format can be reused when the underlying model is swapped ([[methods-overview]], Ch. 4).</span>
- **Thăm dò ngoài dữ liệu** — để học được điều gì đó, phương pháp phải truy vấn hộp đen trên những đầu vào mới, thường là tổng hợp (nhiễu, hoán vị, giá trị trên lưới). Khi các đặc trưng tương quan với nhau, những đầu vào đó có thể phi thực tế, và đây là kiểu thất bại chung của PDP, PFI, giá trị Shapley và LIME.<br><span class="en">**Probing off the data** — to learn anything, the method must query the black box on new, often synthetic inputs (perturbations, permutations, grid values). When features are correlated, those inputs can be unrealistic, which is the shared failure mode of PDP, PFI, Shapley values and LIME.</span>
- **Xấp xỉ** — một số phương pháp thay hộp đen bằng thứ đọc được: [[surrogate-models]] khớp một mô hình hộp trắng thay thế ở mức toàn cục, LIME thì ở mức cục bộ. Giá trị của chúng khi đó phụ thuộc vào [[fidelity]].<br><span class="en">**Approximation** — some methods replace the black box with something readable: [[surrogate-models]] fits a global white-box stand-in, LIME a local one. Their value then depends on [[fidelity]].</span>

## Quan điểm đối lập - <span class="en">The counter-position</span>

[[methods-overview]] (Ch. 4) dẫn lập luận của Rudin rằng với các quyết định hệ trọng, nên dùng mô hình diễn giải được thay vì giải thích một hộp đen sau khi đã có nó. Cuốn sách nhìn nhận nghiêm túc điều này — các chương về mô hình diễn giải được (Ch. 6–11) được đặt trước — nhưng cũng lập luận rằng khi hộp đen dự đoán tốt hơn, các phương pháp hậu kiểm (post-hoc) cho phép giữ lại hiệu năng đó. Ch. 34 ([[future-of-interpretability]]) mô tả sự chuyển dịch từ các mô hình minh bạch nặng giả định sang hộp đen không cần giả định cộng với công cụ độc lập với mô hình như là hướng đi khả dĩ của lĩnh vực.<br><span class="en">[[methods-overview]] (Ch. 4) cites Rudin's argument that for high-stakes decisions one should use an interpretable model instead of explaining a black box after the fact. The book takes this seriously — the interpretable-model chapters (Ch. 6–11) come first — but also argues that when a black box predicts better, post-hoc methods let you keep that performance. Ch. 34 ([[future-of-interpretability]]) frames the shift from assumption-heavy transparent models to assumption-free black boxes plus model-agnostic tools as the likely direction of the field.</span>

## Liên quan - <span class="en">Related</span>

- [[interpretability]]<br><span class="en">[[interpretability]]</span>
- [[ml-terms]]<br><span class="en">[[ml-terms]]</span>
- [[surrogate-models]]<br><span class="en">[[surrogate-models]]</span>
- [[methods-overview]]<br><span class="en">[[methods-overview]]</span>
- [[fidelity]]<br><span class="en">[[fidelity]]</span>
- [[future-of-interpretability]]<br><span class="en">[[future-of-interpretability]]</span>
- [[adversarial-examples]] — tấn công hộp đen chỉ cần quyền truy vấn, đúng loại quyền truy cập mà các phương pháp độc lập với mô hình sử dụng<br><span class="en">[[adversarial-examples]] — black-box attacks need only query access, the same access model-agnostic methods use</span>
