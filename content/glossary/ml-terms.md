---
title: "Thuật ngữ học máy"
category: glossary
chapter: A
status: seed
tags: [glossary, reference]
updated: 2026-07-23
lang: vi
---

# Thuật ngữ học máy - <span class="en">Machine Learning Terms</span>

Bộ từ vựng nền tảng của Phụ lục A — các thuật ngữ ML thuần tuý mà Molnar dùng một cách chính xác xuyên suốt cuốn sách. Hãy đọc cùng với [[interpretability]] và [[fidelity]], hai trang xây dựng bộ từ vựng riêng về khả năng diễn giải (interpretability) trên nền tảng này.<br><span class="en">Appendix A's baseline vocabulary — the plain-ML terms Molnar uses precisely throughout the book. Read alongside [[interpretability]] and [[fidelity]], which build the interpretability-specific vocabulary on top of this foundation.</span>

## Từ vựng ML cốt lõi - <span class="en">Core ML vocabulary</span>

**Thuật toán (Algorithm)**: Một tập hợp các quy tắc/bước được xác định rõ để đi từ đầu vào đến đầu ra — một công thức, không riêng gì cho máy tính.<br><span class="en">**Algorithm**: A defined set of rules/steps that gets you from inputs to an output — a recipe, not specific to computers.</span>

**Học máy (Machine Learning)**: Lớp các phương pháp trong đó một chương trình cải thiện dự đoán (prediction) của mình bằng cách học các khuôn mẫu từ dữ liệu, thay vì được lập trình thủ công một cách tường minh cho mọi quy tắc ("lập trình gián tiếp").<br><span class="en">**Machine Learning**: The class of methods where a program improves its predictions by learning patterns from data, rather than being explicitly hand-coded for every rule ("indirect programming").</span>

**Bộ học (Learner)** (còn gọi là Thuật toán học máy, "bộ quy nạp" (inducer)): Chính quy trình huấn luyện — thứ tiếp nhận dữ liệu và tạo ra một mô hình (ví dụ: thuật toán phát triển cây tạo ra một cây quyết định (decision tree)).<br><span class="en">**Learner** (aka Machine Learning Algorithm, "inducer"): The training procedure itself — the thing that consumes data and produces a model (e.g., the tree-growing algorithm that produces a decision tree).</span>

**Mô hình học máy (Machine Learning Model)**: Sản phẩm đã học được, ánh xạ đầu vào thành dự đoán — trọng số (weight), phép tách (split), tham số, bất kể dạng nào mà bộ học tạo ra. Ký hiệu là f̂ (hoặc f̂(x)). Còn được gọi là "bộ dự đoán" (predictor), "bộ phân loại" (classifier) hoặc "mô hình hồi quy" (regression model) tuỳ theo bài toán.<br><span class="en">**Machine Learning Model**: The learned artifact that maps inputs to predictions — weights, splits, parameters, whatever form the learner produced. Denoted f̂ (or f̂(x)). Also called a "predictor", "classifier", or "regression model" depending on the task.</span>

**Dự đoán (Prediction)**: Đầu ra của mô hình cho một đầu vào cho trước — ký hiệu là f̂(x⁽ⁱ⁾) hoặc ŷ.<br><span class="en">**Prediction**: The model's output for a given input — denoted f̂(x⁽ⁱ⁾) or ŷ.</span>

## Từ vựng về dữ liệu - <span class="en">Data vocabulary</span>

**Bộ dữ liệu (Dataset)**: Một bảng các quan sát được dùng để huấn luyện (hoặc đánh giá) một mô hình; chứa cả đặc trưng lẫn biến mục tiêu.<br><span class="en">**Dataset**: A table of instances used to train (or evaluate) a model; contains both features and target.</span>

**Quan sát (Instance)**: Một hàng của bộ dữ liệu — một điểm dữ liệu (data point)/ví dụ/quan sát đơn lẻ, gồm một vector đặc trưng x⁽ⁱ⁾ và (nếu có nhãn) một biến mục tiêu y⁽ⁱ⁾.<br><span class="en">**Instance**: One row of the dataset — a single data point/example/observation, made of a feature vector x⁽ⁱ⁾ and (if labeled) a target y⁽ⁱ⁾.</span>

**Đặc trưng (Features)**: Các cột đầu vào được dùng để dự đoán biến mục tiêu. Cuốn sách giả định rằng từng đặc trưng riêng lẻ đều diễn giải được đối với con người (ví dụ: "nhiệt độ", "tuổi") — một giả định gánh vác nhiều thứ, vì một đầu vào không diễn giải được sẽ khiến mọi lời giải thích (explanation) về mô hình trở nên vô nghĩa.<br><span class="en">**Features**: The input columns used to predict the target. The book assumes features are individually human-interpretable (e.g., "temperature", "age") — a load-bearing assumption, since an uninterpretable input makes any explanation of the model moot.</span>

**Biến mục tiêu (Target)**: Đại lượng được dự đoán, y (hoặc y⁽ⁱ⁾ cho một quan sát).<br><span class="en">**Target**: The quantity being predicted, y (or y⁽ⁱ⁾ for one instance).</span>

**Bài toán học máy (Machine Learning Task)**: Một bộ dữ liệu đi kèm một loại biến mục tiêu — phân loại, hồi quy, phân tích sống còn, phân cụm hoặc phát hiện ngoại lai, tuỳ thuộc vào loại biến mục tiêu bạn đang dự đoán.<br><span class="en">**Machine Learning Task**: A dataset paired with a target type — classification, regression, survival analysis, clustering, or outlier detection, depending on what kind of target you're predicting.</span>

## Từ vựng về khả năng diễn giải - <span class="en">Interpretability vocabulary</span>

**Mô hình hộp đen (Black Box Model)**: Một mô hình có cơ chế bên trong không thể hiểu được chỉ bằng cách xem xét các tham số của nó. Đủ quan trọng xuyên suốt wiki này để có trang riêng — xem [[black-box]].<br><span class="en">**Black Box Model**: A model whose internal mechanism can't be understood just by inspecting its parameters. Load-bearing enough across this wiki to get its own page — see [[black-box]].</span>

**Hộp trắng (White Box)**: Đối lập với hộp đen — thứ mà cuốn sách này gọi là "mô hình diễn giải được", nơi con người có thể đọc trực tiếp cơ chế bên trong (xem [[interpretability]]).<br><span class="en">**White Box**: The opposite of black box — what this book calls an "interpretable model," where the internals are directly readable by a human (see [[interpretability]]).</span>

**Học máy diễn giải được (Interpretable Machine Learning)**: Thuật ngữ bao trùm cho các phương pháp và mô hình giúp con người hiểu được hành vi và dự đoán của ML — chính chủ đề của cuốn sách, được trình bày chi tiết trong [[interpretability]].<br><span class="en">**Interpretable Machine Learning**: The umbrella term for methods and models that make ML behavior and predictions understandable to humans — the book's own subject, elaborated in [[interpretability]].</span>

## Liên quan - <span class="en">Related</span>
