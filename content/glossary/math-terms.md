---
title: "Thuật ngữ toán học"
category: glossary
chapter: B
status: seed
tags: [glossary, reference, notation]
updated: 2026-07-23
lang: vi
---

# Thuật ngữ toán học - <span class="en">Math Terms</span>

Bảng ký hiệu của Phụ lục B — các quy ước ký hiệu mà Molnar dùng lại trong công thức của mọi chương. Hãy để trang này mở như một bảng tra cứu thay vì đọc từ đầu đến cuối.<br><span class="en">Appendix B's notation key — the symbol conventions Molnar reuses across every chapter's formulas. Keep this page open as a lookup rather than reading it front to back.</span>

## Quan sát và đặc trưng - <span class="en">Instances and features</span>

**x⁽ⁱ⁾**: Vector đặc trưng (feature) của quan sát (instance) thứ i (một hàng dữ liệu).<br><span class="en">**x⁽ⁱ⁾**: The feature vector for the i-th instance (one row of data).</span>

**x_j**: Vector cột các giá trị của một đặc trưng j trên tất cả các quan sát.<br><span class="en">**x_j**: The column vector of one feature j's values across all instances.</span>

**x⁽ⁱ⁾_j**: Một ô đơn lẻ — giá trị của đặc trưng j tại quan sát i.<br><span class="en">**x⁽ⁱ⁾_j**: A single cell — the value of feature j for instance i.</span>

**X**: Toàn bộ ma trận đặc trưng (hàng = quan sát, cột = đặc trưng).<br><span class="en">**X**: The full feature matrix (rows = instances, columns = features).</span>

**n**: Số quan sát (số hàng của X).<br><span class="en">**n**: Number of instances (rows in X).</span>

**p**: Số đặc trưng (số cột của X).<br><span class="en">**p**: Number of features (columns in X).</span>

## Biến mục tiêu - <span class="en">Targets</span>

**y⁽ⁱ⁾**: Giá trị biến mục tiêu (target)/nhãn (label) của quan sát i.<br><span class="en">**y⁽ⁱ⁾**: The target/label value for instance i.</span>

**y** (in đậm): Vector tất cả các giá trị mục tiêu trên toàn bộ dữ liệu.<br><span class="en">**y** (bold): The vector of all target values across the dataset.</span>

## Biến ngẫu nhiên và xác suất - <span class="en">Random variables and probability</span>

**X_j**: Biến ngẫu nhiên mà một đặc trưng j cho trước được mô hình hoá là rút ra từ đó (khác với x_j, cột các giá trị quan sát được đã hiện thực hoá — cuốn sách cẩn thận giữ cho ký hiệu biến ngẫu nhiên và ký hiệu dữ liệu quan sát được khác biệt rõ về mặt hình thức).<br><span class="en">**X_j**: The random variable a given feature j is modeled as drawing from (as opposed to x_j, the observed column of realized values — the book is careful to keep the random-variable and observed-data notations visually distinct).</span>

**X** (tập hợp): Cách viết tắt cho "tất cả các biến ngẫu nhiên", tức là phiên bản biến ngẫu nhiên tương ứng của ma trận đặc trưng.<br><span class="en">**X** (the set): Shorthand for "all the random variables," i.e., the random-variable counterpart of the feature matrix.</span>

**ℙ**: Độ đo/toán tử xác suất — "xác suất của".<br><span class="en">**ℙ**: The probability measure/operator — "the probability of."</span>

**ℙ(X_j = c)**: Xác suất để biến ngẫu nhiên X_j nhận giá trị cụ thể c.<br><span class="en">**ℙ(X_j = c)**: The probability that random variable X_j takes the specific value c.</span>

## Liên quan - <span class="en">Related</span>
