---
title: "Thuật ngữ toán học"
category: glossary
chapter: B
status: fleshed-out
tags: [glossary, reference, notation]
updated: 2026-12-02
lang: vi
---

# Thuật ngữ toán học - <span class="en">Math Terms</span>

Nguồn: Phụ lục B của sách ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ), [bản gốc](https://christophm.github.io/interpretable-ml-book/math-terms.html))<br><span class="en">Source: Appendix B of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ), [original](https://christophm.github.io/interpretable-ml-book/math-terms.html))</span>

Bảng tra ký hiệu của Phụ lục B — các quy ước ký hiệu mà Molnar dùng lại trong công thức của mọi chương. Hãy mở trang này để tra cứu thay vì đọc từ đầu đến cuối. Ý nghĩa ML của từng đối tượng nằm ở [[ml-terms]].<br><span class="en">Appendix B's notation key — the symbol conventions Molnar reuses across every chapter's formulas. Keep this page open as a lookup rather than reading it front to back. The ML meaning of each object is in [[ml-terms]].</span>

## Dữ liệu quan sát được (chữ thường, in đậm cho vector/ma trận) - <span class="en">Observed data (lower case, bold for vectors/matrices)</span>

| Ký hiệu<br><span class="en">Symbol</span> | Ý nghĩa<br><span class="en">Meaning</span> |
|---|---|
| $x^{(i)}$ | vector đặc trưng của quan sát thứ $i$ (một hàng)<br><span class="en">feature vector of the $i$-th instance (one row)</span> |
| $x_j$ | các giá trị của đặc trưng $j$ trên các quan sát (một cột)<br><span class="en">values of feature $j$ across instances (one column)</span> |
| $x^{(i)}_j$ | giá trị của đặc trưng $j$ tại quan sát $i$ (một ô)<br><span class="en">value of feature $j$ for instance $i$ (one cell)</span> |
| $\mathbf{X}$<br><span class="en">$\mathbf{X}$</span> | ma trận đặc trưng: hàng là quan sát, cột là đặc trưng<br><span class="en">feature matrix: rows are instances, columns are features</span> |
| $y^{(i)}$ | giá trị mục tiêu của quan sát $i$<br><span class="en">target value of instance $i$</span> |
| $\mathbf{y}$<br><span class="en">$\mathbf{y}$</span> | vector chứa mọi giá trị mục tiêu<br><span class="en">vector of all target values</span> |
| $n$ | số quan sát (số hàng của $\mathbf{X}$)<br><span class="en">number of instances (rows of $\mathbf{X}$)</span> |
| $p$ | số đặc trưng (số cột của $\mathbf{X}$)<br><span class="en">number of features (columns of $\mathbf{X}$)</span> |

## Biến ngẫu nhiên (chữ hoa) - <span class="en">Random variables (upper case)</span>

| Ký hiệu<br><span class="en">Symbol</span> | Ý nghĩa<br><span class="en">Meaning</span> |
|---|---|
| $X_j$ | biến ngẫu nhiên ứng với đặc trưng $j$<br><span class="en">random variable for feature $j$</span> |
| $X$ | tập hợp tất cả các biến ngẫu nhiên<br><span class="en">set of all the random variables</span> |
| $\mathbb{P}$<br><span class="en">$\mathbb{P}$</span> | độ đo xác suất<br><span class="en">probability measure</span> |
| $\mathbb{P}(X_j = c)$<br><span class="en">$\mathbb{P}(X_j = c)$</span> | xác suất để $X_j$ nhận giá trị $c$<br><span class="en">probability that $X_j$ takes the value $c$</span> |

## Vì sao sự phân biệt chữ hoa/chữ thường lại quan trọng - <span class="en">Why the case distinction matters</span>

Sự phân tách giữa biến ngẫu nhiên viết hoa và giá trị quan sát viết thường không chỉ là hình thức — một số phương pháp được định nghĩa chính bởi việc chúng lấy trung bình theo *phân phối nào*:<br><span class="en">The split between upper-case random variables and lower-case observed values is not cosmetic — several methods are defined by *which distribution* they average over:</span>

- [[partial-dependence-plot]]: $\hat{f}_S(x_S) = \mathbb{E}_{X_C}[\hat{f}(x_S, X_C)]$ lấy trung bình theo phân phối **biên** của các đặc trưng còn lại $X_C$; nó được ước lượng bằng cách thế vào các giá trị quan sát $x_C^{(i)}$.<br><span class="en">[[partial-dependence-plot]]: $\hat{f}_S(x_S) = \mathbb{E}_{X_C}[\hat{f}(x_S, X_C)]$ averages over the **marginal** distribution of the other features $X_C$; it is estimated by plugging in the observed $x_C^{(i)}$.</span>
- [[accumulated-local-effects]]: lấy trung bình theo phân phối **có điều kiện** của $X_C$ khi biết $X_S$, và đó là điều khiến nó vững trước các đặc trưng tương quan.<br><span class="en">[[accumulated-local-effects]]: averages over the **conditional** distribution of $X_C$ given $X_S$, which is what makes it robust to correlated features.</span>
- [[shapley-values]] / [[shap]]: giá trị của một liên minh là một kỳ vọng theo các đặc trưng vắng mặt, ví dụ $\mathbb{E}_{X_{-j}}[\hat{f}(x_j, X_{-j})]$.<br><span class="en">[[shapley-values]] / [[shap]]: the value of a coalition is an expectation over the absent features, e.g. $\mathbb{E}_{X_{-j}}[\hat{f}(x_j, X_{-j})]$.</span>
- [[permutation-feature-importance]]: PFI biên và PFI có điều kiện khác nhau ở chỗ $X_j$ được rút từ $\mathbb{P}(X_j)$ hay từ $\mathbb{P}(X_j \mid X_{-j})$.<br><span class="en">[[permutation-feature-importance]]: marginal vs. conditional PFI differ in whether $X_j$ is drawn from $\mathbb{P}(X_j)$ or $\mathbb{P}(X_j \mid X_{-j})$.</span>

## Các ký hiệu phụ lục không liệt kê - <span class="en">Symbols the appendix doesn't list</span>

Một vài ký hiệu lặp lại được định nghĩa trong các chương thay vì trong phụ lục: $\hat{f}$ cho mô hình đã huấn luyện (Phụ lục A), $S$ và $C$ cho "các đặc trưng quan tâm" và "phần bù" (Ch. 19–22), $\phi_j$ cho một giá trị Shapley (Ch. 17), $\mathbf{z}'$ cho một vector [[coalition]] (liên minh) (Ch. 18), $M$ cho số đặc trưng trong chương SHAP, $\beta_j$ cho trọng số hồi quy (Ch. 6–8).<br><span class="en">A few recurring symbols are defined in the chapters rather than the appendix: $\hat{f}$ for the trained model (Appendix A), $S$ and $C$ for "features of interest" and "complement" (Ch. 19–22), $\phi_j$ for a Shapley value (Ch. 17), $\mathbf{z}'$ for a [[coalition]] vector (Ch. 18), $M$ for the number of features in the SHAP chapter, $\beta_j$ for regression weights (Ch. 6–8).</span>

## Liên quan - <span class="en">Related</span>

- [[ml-terms]]<br><span class="en">[[ml-terms]]</span>
- [[interpretability]]<br><span class="en">[[interpretability]]</span>
- [[partial-dependence-plot]]<br><span class="en">[[partial-dependence-plot]]</span>
- [[accumulated-local-effects]]<br><span class="en">[[accumulated-local-effects]]</span>
- [[shapley-values]]<br><span class="en">[[shapley-values]]</span>
- [[coalition]]<br><span class="en">[[coalition]]</span>
