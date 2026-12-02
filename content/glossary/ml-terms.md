---
title: "Thuật ngữ học máy"
category: glossary
chapter: A
status: fleshed-out
tags: [glossary, reference]
updated: 2026-12-02
lang: vi
---

# Thuật ngữ học máy - <span class="en">Machine Learning Terms</span>

Nguồn: Phụ lục A của sách ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ), [bản gốc](https://christophm.github.io/interpretable-ml-book/what-is-machine-learning.html))<br><span class="en">Source: Appendix A of the book ([raw](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ), [original](https://christophm.github.io/interpretable-ml-book/what-is-machine-learning.html))</span>

Bộ từ vựng nền tảng của Phụ lục A — các thuật ngữ ML thông thường mà Molnar dùng một cách chính xác trong suốt cuốn sách. Phụ lục này tồn tại "để tránh nhầm lẫn do sự mơ hồ": những từ như *mô hình* (model), *thuật toán* (algorithm) và *bộ học* (learner) thường được dùng lỏng lẻo trong giao tiếp ML hằng ngày, còn cuốn sách thì tách bạch chúng. Đọc cùng với [[math-terms]] (ký hiệu cho chính các đối tượng này) và [[interpretability]] (bộ từ vựng riêng về khả năng diễn giải được xây dựng trên nền này).<br><span class="en">Appendix A's baseline vocabulary — the plain-ML terms Molnar uses precisely throughout the book. The appendix exists "to avoid confusion due to ambiguity": words like *model*, *algorithm* and *learner* are used loosely in everyday ML talk, and the book keeps them apart. Read alongside [[math-terms]] (the notation for the same objects) and [[interpretability]] (the interpretability-specific vocabulary built on top).</span>

## Thuật toán, bộ học và mô hình - <span class="en">Algorithms, learners and models</span>

**Thuật toán (Algorithm)**: Một tập quy tắc mà máy tuân theo để đạt một mục tiêu — một công thức xác định đầu vào, đầu ra và mọi bước ở giữa. Công thức nấu ăn là ví dụ của cuốn sách: nguyên liệu đi vào, món ăn đi ra, các bước chế biến ở giữa.<br><span class="en">**Algorithm**: A set of rules a machine follows to reach a goal — a recipe that fixes inputs, output and every step in between. A cooking recipe is the book's example: ingredients in, dish out, instructions in the middle.</span>

**Học máy (Machine Learning)**: Các phương pháp cho phép máy tính học từ dữ liệu để đưa ra và cải thiện dự đoán (ung thư, doanh số hằng tuần, vỡ nợ tín dụng). Phụ lục gọi đây là sự chuyển dịch từ "lập trình thông thường", nơi mọi chỉ dẫn đều được viết ra, sang "lập trình gián tiếp" thông qua dữ liệu.<br><span class="en">**Machine Learning**: Methods that let computers learn from data to make and improve predictions (cancer, weekly sales, credit default). The appendix calls it a shift from "normal programming", where every instruction is written out, to "indirect programming" through data.</span>

**Bộ học (Learner)** (thuật toán học máy, "bộ quy nạp" – inducer): Chương trình *học* ra một mô hình từ dữ liệu, ví dụ một "bộ quy nạp cây" (tree inducer) cho cây quyết định.<br><span class="en">**Learner** (Machine Learning Algorithm, "inducer"): The program that *learns* a model from data, e.g. a "tree inducer" for decision trees.</span>

**Mô hình học máy (Machine Learning Model)**: Chương trình *đã học được* ánh xạ đầu vào thành dự đoán — các trọng số của mô hình tuyến tính hay mạng nơ-ron, các phép tách của một cây. Còn được gọi là "bộ dự đoán" (predictor), "bộ phân loại" (classifier) hoặc "mô hình hồi quy" (regression model). Trong công thức, nó là $\hat{f}$ hoặc $\hat{f}(x)$.<br><span class="en">**Machine Learning Model**: The *learned* program that maps inputs to predictions — the weights of a linear model or neural network, the splits of a tree. Also called "predictor", "classifier" or "regression model". In formulas it is $\hat{f}$ or $\hat{f}(x)$.</span>

Tóm tắt một dòng mà phụ lục đưa ra: bộ học học ra mô hình từ dữ liệu huấn luyện có nhãn; mô hình đưa ra dự đoán. Sự phân biệt này quan trọng cho việc diễn giải — chẳng hạn [[lofo-importance]] giải thích *bộ học* nhiều ngang với giải thích mô hình, vì nó huấn luyện lại.<br><span class="en">The one-line summary the appendix gives: a learner learns a model from labeled training data; the model makes predictions. The distinction matters for interpretation — [[lofo-importance]], for instance, explains the *learner* as much as the model, because it retrains.</span>

## Dữ liệu - <span class="en">Data</span>

**Bộ dữ liệu (Dataset)**: Bảng mà máy học từ đó, chứa các đặc trưng và biến mục tiêu; khi được dùng để quy nạp ra mô hình, nó là *dữ liệu huấn luyện*.<br><span class="en">**Dataset**: The table the machine learns from, containing features and target; used to induce a model, it is the *training data*.</span>

**Quan sát (Instance)**: Một hàng của bộ dữ liệu — còn gọi là điểm (dữ liệu), ví dụ, quan sát. Nó gồm các giá trị đặc trưng $x^{(i)}$ và, nếu biết, biến mục tiêu $y^{(i)}$.<br><span class="en">**Instance**: One row of the dataset — also (data) point, example, observation. It consists of feature values $x^{(i)}$ and, if known, the target $y^{(i)}$.</span>

**Đặc trưng (Features)**: Các đầu vào, mỗi đặc trưng một cột. Cuốn sách giả định các đặc trưng diễn giải được (nhiệt độ, chiều cao). Sách gọi đây là "một giả định lớn": nếu đầu vào đã khó hiểu thì mô hình còn khó hiểu hơn. Đây chính là khoảng trống mà các chương về mạng nơ-ron giải quyết ([[learned-features]], [[detecting-concepts]]).<br><span class="en">**Features**: The inputs, one column each. The book assumes features are interpretable (temperature, height). It calls this "a big assumption": if the inputs are hard to understand, the model is harder still. This is exactly the gap the neural-network chapters address ([[learned-features]], [[detecting-concepts]]).</span>

**Biến mục tiêu (Target)**: Thứ mà máy học để dự đoán, $y$ hoặc $y^{(i)}$.<br><span class="en">**Target**: What the machine learns to predict, $y$ or $y^{(i)}$.</span>

**Bài toán học máy (Machine Learning Task)**: Bộ dữ liệu cộng với biến mục tiêu; tùy loại biến mục tiêu mà đó là phân loại, hồi quy, phân tích sống sót, phân cụm hay phát hiện ngoại lai.<br><span class="en">**Machine Learning Task**: Dataset plus target; by target type it is classification, regression, survival analysis, clustering or outlier detection.</span>

**Dự đoán (Prediction)**: "Phỏng đoán" của mô hình cho biến mục tiêu, $\hat{f}(x^{(i)})$ hoặc $\hat{y}$.<br><span class="en">**Prediction**: The model's "guess" for the target, $\hat{f}(x^{(i)})$ or $\hat{y}$.</span>

## Từ vựng về khả năng diễn giải - <span class="en">Interpretability vocabulary</span>

**Mô hình hộp đen / hộp trắng (Black Box Model / White Box)**: Các mô hình không hoặc có bộc lộ cơ chế của mình qua tham số; hộp trắng chính là *mô hình diễn giải được* trong sách. Các phương pháp độc lập với mô hình coi mọi mô hình là hộp đen — xem [[black-box]].<br><span class="en">**Black Box Model / White Box**: Models that do or don't reveal their mechanism through their parameters; the white box is the book's *interpretable model*. Model-agnostic methods treat every model as a black box — see [[black-box]].</span>

**Học máy diễn giải được (Interpretable Machine Learning)**: Các phương pháp và mô hình giúp con người hiểu được hành vi và dự đoán của hệ thống ML — chủ đề của cuốn sách, được trình bày kỹ trong [[interpretability]] và [[methods-overview]].<br><span class="en">**Interpretable Machine Learning**: Methods and models that make the behavior and predictions of ML systems understandable to humans — the book's subject, unpacked in [[interpretability]] and [[methods-overview]].</span>

## Liên quan - <span class="en">Related</span>

- [[math-terms]]<br><span class="en">[[math-terms]]</span>
- [[interpretability]]<br><span class="en">[[interpretability]]</span>
- [[black-box]]<br><span class="en">[[black-box]]</span>
- [[fidelity]]<br><span class="en">[[fidelity]]</span>
- [[data-and-models]] — các bộ dữ liệu và mô hình mà ví dụ trong sách sử dụng<br><span class="en">[[data-and-models]] — the datasets and models the book's examples use</span>
- [[methods-overview]]<br><span class="en">[[methods-overview]]</span>
