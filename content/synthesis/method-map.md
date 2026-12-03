---
title: "Bản đồ phương pháp"
category: synthesis
status: fleshed-out
tags: [taxonomy, method-selection, overview, model-agnostic, model-specific]
updated: 2026-12-02
lang: vi
---

# Bản đồ phương pháp - <span class="en">Method Map</span>

Trang tổng hợp bao quát mọi chương về phương pháp của cuốn sách (Ch. 6–31). Trang này xây dựng trên hệ phân loại trong [[methods-overview]] (Ch. 4) và ba mục tiêu trong [[goals-of-interpretability]] (Ch. 3), nhưng nhiệm vụ của nó khác: Ch. 4 *định nghĩa* các hạng mục, còn trang này *đặt từng phương pháp* vào chúng và vẽ ra mối liên hệ giữa các phương pháp, để bạn có thể trả lời câu hỏi "tôi nên dùng phương pháp nào, và nó liên quan đến những gì?" ở cùng một chỗ.<br><span class="en">Synthesis page covering every method chapter of the book (Ch. 6–31). It builds on the taxonomy in [[methods-overview]] (Ch. 4) and the three goals in [[goals-of-interpretability]] (Ch. 3), but its job is different: Ch. 4 *defines* the categories, this page *places every method* on them and draws the lines between methods, so you can answer "which method should I use, and what is it related to?" in one place.</span>

Năm góc nhìn về cùng 26 phương pháp:<br><span class="en">Five views of the same 26 methods:</span>

1. [Bảng tổng](#1-master-table) — mọi phương pháp trên cùng một hệ trục.<br><span class="en">[Master table](#1-master-table) — every method on the same axes.</span>
2. [Phả hệ](#2-lineage-how-methods-build-on-each-other) — phương pháp nào được xây dựng từ, khắc phục, hoặc là ảnh phản chiếu của phương pháp nào.<br><span class="en">[Lineage](#2-lineage-how-methods-build-on-each-other) — which method is built from, fixes, or mirrors which.</span>
3. [Câu hỏi → phương pháp](#3-question--method) — bắt đầu từ điều bạn muốn biết.<br><span class="en">[Question → method](#3-question--method) — start from what you want to know.</span>
4. [Các kiểu thất bại chung](#4-shared-failure-modes) — cùng những điểm yếu lặp lại ở nhiều họ phương pháp.<br><span class="en">[Shared failure modes](#4-shared-failure-modes) — the same weak spots recur across families.</span>
5. [Dạng đầu ra](#5-what-the-explanation-looks-like) — thứ bạn thực sự được xem.<br><span class="en">[Output shape](#5-what-the-explanation-looks-like) — what you actually get to look at.</span>

---<br><span class="en">---</span>

## 1. Bảng tổng - <span class="en">1. Master table</span>

**Các trục.** *Thiết kế*: diễn giải được ngay từ thiết kế (interpretable by design) so với hậu kiểm (post-hoc). *Độc lập*: phương pháp có chỉ cần đầu vào/đầu ra (truy cập kiểu [[black-box]]) hay không? *Phạm vi*: một dự đoán (prediction) (cục bộ (local)) so với toàn bộ mô hình (toàn cục (global)).<br><span class="en">**Axes.** *Design*: interpretable by design vs. post-hoc. *Agnostic*: does it need only inputs/outputs ([[black-box]] access)? *Scope*: one prediction (local) vs. the whole model (global).</span>

### Diễn giải được ngay từ thiết kế (Ch. 6–11) - <span class="en">Interpretable by design (Ch. 6–11)</span>

| Ch<br><span class="en">Ch</span> | Phương pháp<br><span class="en">Method</span> | Phạm vi<br><span class="en">Scope</span> | Đọc như là<br><span class="en">Read it as</span> | Lưu ý chính<br><span class="en">Main caveat</span> |
|---|---|---|---|---|
| 6 | [[linear-regression]]<br><span class="en">[[linear-regression]]</span> | toàn cục + cục bộ<br><span class="en">global + local</span> | trọng số (weight) = mức thay đổi của dự đoán trên mỗi đơn vị của đặc trưng (feature), các đặc trưng khác giữ cố định<br><span class="en">weight = change in prediction per unit of feature, others fixed</span> | giả định tính tuyến tính/cộng tính; các đặc trưng tương quan với nhau (correlated) khiến trọng số không ổn định<br><span class="en">linearity/additivity assumed; correlated features make weights unstable</span> |
| 7 | [[logistic-regression]]<br><span class="en">[[logistic-regression]]</span> | toàn cục + cục bộ<br><span class="en">global + local</span> | trọng số = mức thay đổi theo cấp nhân của **odds**<br><span class="en">weight = multiplicative change in the **odds**</span> | odds/log odds không trực quan; hiện tượng tách biệt hoàn toàn làm hỏng việc khớp mô hình<br><span class="en">odds/log-odds are unintuitive; complete separation breaks fitting</span> |
| 8 | [[glm-gam]]<br><span class="en">[[glm-gam]]</span> | toàn cục + cục bộ<br><span class="en">global + local</span> | hàm liên kết (link function) + tương tác (interaction) + các số hạng trơn (spline)<br><span class="en">link function + interactions + smooth (spline) terms</span> | mỗi cách khắc phục lại thêm số hạng và làm giảm tính dễ đọc<br><span class="en">every fix adds terms and costs readability</span> |
| 9 | [[decision-tree]]<br><span class="en">[[decision-tree]]</span> | toàn cục + cục bộ<br><span class="en">global + local</span> | đường đi qua các phép tách (split) từ gốc đến lá (leaf)<br><span class="en">path of splits from root to leaf</span> | không ổn định trước những thay đổi nhỏ của dữ liệu; đầu ra dạng hàm bậc thang<br><span class="en">unstable to small data changes; step-function output</span> |
| 10 | [[decision-rules]]<br><span class="en">[[decision-rules]]</span> | toàn cục + cục bộ<br><span class="en">global + local</span> | danh sách hoặc tập luật IF-THEN (OneR, RIPPER, BRL)<br><span class="en">IF-THEN list or set (OneR, RIPPER, BRL)</span> | vụng về với các quan hệ tuyến tính; các luật chồng lấn nhau trong tập luật<br><span class="en">awkward for linear relationships; rule overlap in sets</span> |
| 11 | [[rulefit]]<br><span class="en">[[rulefit]]</span> | toàn cục + cục bộ<br><span class="en">global + local</span> | các luật khai thác từ cây được dùng làm đặc trưng trong một mô hình Lasso<br><span class="en">tree-mined rules as features in a Lasso model</span> | vẫn có thể kết thúc với rất nhiều luật; tầm quan trọng của các luật chồng lấn nhau<br><span class="en">can still end up with many rules; overlapping rule importance</span> |

### Cục bộ độc lập với mô hình (model-agnostic) (Ch. 12–18) - <span class="en">Local model-agnostic (Ch. 12–18)</span>

| Ch<br><span class="en">Ch</span> | Phương pháp<br><span class="en">Method</span> | Họ<br><span class="en">Family</span> | Đọc như là<br><span class="en">Read it as</span> | Lưu ý chính<br><span class="en">Main caveat</span> |
|---|---|---|---|---|
| 12 | [[ceteris-paribus]]<br><span class="en">[[ceteris-paribus]]</span> | độ nhạy<br><span class="en">sensitivity</span> | đường cong dự đoán khi **một** đặc trưng của **một** quan sát (instance) thay đổi<br><span class="en">prediction curve when **one** feature of **one** instance varies</span> | có thể ngoại suy (extrapolation) vào những tổ hợp đặc trưng bất khả thi<br><span class="en">can extrapolate into impossible feature combinations</span> |
| 13 | [[individual-conditional-expectation]]<br><span class="en">[[individual-conditional-expectation]]</span> | độ nhạy<br><span class="en">sensitivity</span> | nhiều đường cong CP chồng lên nhau (mỗi quan sát một đường)<br><span class="en">many CP curves overlaid (one per instance)</span> | vẽ chồng quá dày; cùng nguy cơ ngoại suy<br><span class="en">overplotting; same extrapolation risk</span> |
| 14 | [[lime]]<br><span class="en">[[lime]]</span> | phân bổ (mô hình thay thế (surrogate))<br><span class="en">attribution (surrogate)</span> | trọng số của một mô hình thưa được khớp trên các lân cận (neighborhood) bị nhiễu (perturbed)<br><span class="en">weights of a sparse model fit to perturbed neighbors</span> | lựa chọn độ rộng kernel (kernel width); lời giải thích (explanation) không ổn định giữa các lần chạy<br><span class="en">kernel width choice; explanations unstable across runs</span> |
| 15 | [[counterfactual-explanations]]<br><span class="en">[[counterfactual-explanations]]</span> | ví dụ tương phản<br><span class="en">contrastive example</span> | thay đổi nhỏ nhất làm lật ngược dự đoán<br><span class="en">smallest change that flips the prediction</span> | có nhiều lời giải thích phản thực hợp lệ ([[rashomon-effect]]); phải chọn một<br><span class="en">many valid counterfactuals ([[rashomon-effect]]); must pick one</span> |
| 16 | [[anchors]]<br><span class="en">[[anchors]]</span> | luật có phạm vi (scoped rule)<br><span class="en">scoped rule</span> | luật IF-THEN giữ cố định dự đoán, kèm độ chính xác (precision) + độ bao phủ (coverage)<br><span class="en">IF-THEN rule that keeps the prediction fixed, with precision + coverage</span> | cần rời rạc hoá và tinh chỉnh; có thể không tìm được neo nào có độ bao phủ cao<br><span class="en">needs discretization and tuning; may find no high-coverage anchor</span> |
| 17 | [[shapley-values]]<br><span class="en">[[shapley-values]]</span> | phân bổ (lý thuyết trò chơi)<br><span class="en">attribution (game theory)</span> | phần chia công bằng của (dự đoán − dự đoán trung bình) cho mỗi đặc trưng<br><span class="en">fair share of (prediction − average prediction) per feature</span> | tốn kém; kết quả phụ thuộc vào dữ liệu nền; dễ bị hiểu nhầm thành "tác động của việc loại bỏ đặc trưng"<br><span class="en">expensive; result depends on background data; easy to misread as "effect of removing the feature"</span> |
| 18 | [[shap]]<br><span class="en">[[shap]]</span> | phân bổ + biểu đồ toàn cục<br><span class="en">attribution + global plots</span> | ước lượng Shapley (KernelSHAP, TreeSHAP) và các biểu đồ tổng hợp<br><span class="en">Shapley estimation (KernelSHAP, TreeSHAP) and aggregate plots</span> | thừa hưởng các lưu ý của Shapley; lựa chọn bộ ước lượng làm thay đổi câu trả lời<br><span class="en">inherits Shapley caveats; estimator choice changes the answer</span> |

### Toàn cục độc lập với mô hình (Ch. 19–26) - <span class="en">Global model-agnostic (Ch. 19–26)</span>

| Ch<br><span class="en">Ch</span> | Phương pháp<br><span class="en">Method</span> | Họ<br><span class="en">Family</span> | Đọc như là<br><span class="en">Read it as</span> | Lưu ý chính<br><span class="en">Main caveat</span> |
|---|---|---|---|---|
| 19 | [[partial-dependence-plot]]<br><span class="en">[[partial-dependence-plot]]</span> | tác động của đặc trưng (feature effect)<br><span class="en">feature effect</span> | dự đoán trung bình khi một đặc trưng thay đổi (trung bình của các đường ICE)<br><span class="en">average prediction as one feature varies (average of ICE)</span> | giả định tính độc lập; che giấu các tác động không đồng nhất<br><span class="en">assumes independence; hides heterogeneous effects</span> |
| 20 | [[accumulated-local-effects]]<br><span class="en">[[accumulated-local-effects]]</span> | tác động của đặc trưng (feature effect)<br><span class="en">feature effect</span> | các chênh lệch dự đoán cục bộ được tích lũy trong từng khoảng<br><span class="en">accumulated local prediction differences within intervals</span> | lựa chọn khoảng chia; khó giải thích hơn cho người không chuyên<br><span class="en">interval choice; harder to explain to non-experts</span> |
| 21 | [[feature-interaction]]<br><span class="en">[[feature-interaction]]</span> | cường độ tương tác<br><span class="en">interaction strength</span> | thống kê H: tỷ lệ phương sai do tương tác gây ra<br><span class="en">H-statistic: share of variance due to interaction</span> | tốn kém; ước lượng nhiễu; không có sẵn kiểm định ý nghĩa thống kê<br><span class="en">expensive; noisy estimates; no built-in significance test</span> |
| 22 | [[functional-decomposition]]<br><span class="en">[[functional-decomposition]]</span> | lý thuyết<br><span class="en">theory</span> | dự đoán = hệ số chặn (intercept) + các tác động chính + các tương tác<br><span class="en">prediction = intercept + main effects + interactions</span> | là một khung lý thuyết hơn là một công cụ; phép phân rã không duy nhất nếu không có ràng buộc<br><span class="en">a framework more than a tool; decomposition is not unique without constraints</span> |
| 23 | [[permutation-feature-importance]]<br><span class="en">[[permutation-feature-importance]]</span> | tầm quan trọng<br><span class="en">importance</span> | mức tăng hàm mất mát (loss) sau khi xáo trộn một đặc trưng<br><span class="en">loss increase after shuffling one feature</span> | đặc trưng tương quan → ngoại suy; kết quả thay đổi theo lần xáo trộn<br><span class="en">correlated features → extrapolation; result varies with the shuffle</span> |
| 24 | [[lofo-importance]]<br><span class="en">[[lofo-importance]]</span> | tầm quan trọng<br><span class="en">importance</span> | mức tăng hàm mất mát sau khi **huấn luyện lại** mà không có đặc trưng đó<br><span class="en">loss increase after **retraining** without the feature</span> | giải thích thuật toán học, không phải mô hình đã khớp; các đặc trưng tương quan chia sẻ (che giấu) tầm quan trọng<br><span class="en">explains the learning algorithm, not the fitted model; correlated features share (hide) importance</span> |
| 25 | [[surrogate-models]]<br><span class="en">[[surrogate-models]]</span> | mô hình thay thế<br><span class="en">surrogate</span> | mô hình diễn giải được được khớp trên các dự đoán của hộp đen (black box)<br><span class="en">interpretable model fit to the black box's predictions</span> | kết luận là về mô hình thay thế; hãy kiểm tra [[fidelity]] (R²)<br><span class="en">conclusions are about the surrogate; check [[fidelity]] (R²)</span> |
| 26 | [[prototypes-and-criticisms]]<br><span class="en">[[prototypes-and-criticisms]]</span> | dựa trên ví dụ<br><span class="en">example-based</span> | các quan sát đại diện + các quan sát được đại diện kém (MMD-critic)<br><span class="en">representative instances + poorly represented ones (MMD-critic)</span> | số lượng nguyên mẫu (prototype)/phản mẫu (criticism) được chọn thủ công<br><span class="en">number of prototypes/criticisms chosen by hand</span> |

### Đặc thù cho mô hình (model-specific): mạng nơ-ron (Ch. 27–31) - <span class="en">Model-specific: neural networks (Ch. 27–31)</span>

| Ch<br><span class="en">Ch</span> | Phương pháp<br><span class="en">Method</span> | Câu hỏi<br><span class="en">Question</span> | Lưu ý chính<br><span class="en">Main caveat</span> |
|---|---|---|---|
| 27 | [[learned-features]]<br><span class="en">[[learned-features]]</span> | một đơn vị (unit)/kênh (channel) phản ứng với điều gì? (trực quan hoá đặc trưng (feature visualization), mổ xẻ mạng (network dissection))<br><span class="en">what does a unit/channel respond to? (feature visualization, network dissection)</span> | các đơn vị thường không ứng gọn với một khái niệm; các hình trực quan cũng cần được diễn giải<br><span class="en">units are often not cleanly one concept; visualizations need interpretation</span> |
| 28 | [[saliency-maps]]<br><span class="en">[[saliency-maps]]</span> | những điểm ảnh nào quan trọng cho dự đoán này? (gradient, Grad-CAM, …)<br><span class="en">which pixels mattered for this prediction? (gradients, Grad-CAM, …)</span> | một số phương pháp không qua được các kiểm tra tính hợp lý; có thể trông hợp lý nhưng lại không trung thực<br><span class="en">several methods fail sanity checks; can look plausible yet be unfaithful</span> |
| 29 | [[detecting-concepts]]<br><span class="en">[[detecting-concepts]]</span> | mạng có sử dụng một khái niệm của con người không? (TCAV, nút cổ chai khái niệm (concept bottleneck))<br><span class="en">does the network use a human concept? (TCAV, concept bottlenecks)</span> | cần các ví dụ khái niệm có gán nhãn; lựa chọn khái niệm quyết định câu trả lời<br><span class="en">needs labelled concept examples; concept choice drives the answer</span> |
| 30 | [[adversarial-examples]]<br><span class="en">[[adversarial-examples]]</span> | dự đoán có thể bị lật ngược bởi những thay đổi nhỏ xíu như thế nào?<br><span class="en">how can the prediction be flipped by tiny changes?</span> | một lăng kính tấn công/độ bền vững (robustness), tự nó không phải là một lời giải thích<br><span class="en">an attack/robustness lens, not an explanation by itself</span> |
| 31 | [[influential-instances]]<br><span class="en">[[influential-instances]]</span> | những điểm huấn luyện nào đã dẫn dắt dự đoán/mô hình này?<br><span class="en">which training points drove this prediction/model?</span> | chẩn đoán bằng xoá điểm cần huấn luyện lại; hàm ảnh hưởng (influence function) chỉ là xấp xỉ<br><span class="en">deletion diagnostics need retraining; influence functions approximate</span> |

Ghi chú về Ch. 31: chẩn đoán bằng xoá điểm (huấn luyện lại mà không có một điểm) là độc lập với mô hình; hàm ảnh hưởng cần một mô hình khả vi. Cuốn sách xếp chương này vào phần mạng nơ-ron, và bản đồ giữ nguyên vị trí đó.<br><span class="en">Note on Ch. 31: deletion diagnostics (retrain without one point) are model-agnostic; influence functions need a differentiable model. The book files the chapter under neural networks, the map keeps that placement.</span>

---<br><span class="en">---</span>

## 2. Phả hệ: các phương pháp xây dựng trên nhau như thế nào - <span class="en">2. Lineage: how methods build on each other</span>

Mũi tên liền = "được xây dựng từ / tổng quát hoá"; nét chấm = "ảnh phản chiếu hoặc họ hàng gần".<br><span class="en">Solid arrows = "is built from / generalizes"; dotted = "mirror image or close cousin".</span>

```mermaid
graph LR
  LR[Linear regression] --> LOG[Logistic regression]
  LR --> GAM[GLM / GAM]
  DT[Decision tree] --> RF[RuleFit]
  DR[Decision rules] --> RF
  LR --> RF
  DR -.-> ANC[Anchors]

  CP[Ceteris paribus] --> ICE
  ICE -->|average| PDP
  PDP -->|fix correlation| ALE
  PDP --> H[H-statistic]
  FD[Functional decomposition] --> PDP
  FD --> ALE
  FD --> H

  SV[Shapley values] --> SHAP
  LIME -->|weighted regression trick| SHAP
  LR -.->|surrogate type| LIME
  LIME -.->|local vs global| SUR[Global surrogate]

  PFI[Permutation importance] -.->|shuffle vs retrain| LOFO
  SHAP -.->|SHAP importance| PFI

  CF[Counterfactuals] -.->|same search, opposite intent| ADV[Adversarial examples]
  PC[Prototypes & criticisms] -.->|data view vs training-effect view| INF[Influential instances]
  SHAP -.->|pixel attribution| SAL[Saliency maps]
  LF[Learned features] --> DC[Detecting concepts]
```

Năm chuỗi cần ghi nhớ:<br><span class="en">Five chains to remember:</span>

- **Chuỗi độ nhạy.** [[ceteris-paribus]] (một quan sát, một đặc trưng) → chồng nhiều đường lên = [[individual-conditional-expectation|ICE]] → lấy trung bình = [[partial-dependence-plot|PDP]] → thay việc lấy trung bình theo phân phối biên bằng các chênh lệch cục bộ = [[accumulated-local-effects|ALE]]. Mỗi bước đánh đổi chi tiết lấy tóm tắt, còn ALE lấy lại được độ bền vững trước tương quan.<br><span class="en">**Sensitivity chain.** [[ceteris-paribus]] (one instance, one feature) → overlay many = [[individual-conditional-expectation|ICE]] → average them = [[partial-dependence-plot|PDP]] → replace marginal averaging with local differences = [[accumulated-local-effects|ALE]]. Each step trades detail for summary, ALE trades back robustness to correlation.</span>
- **Chuỗi phân rã.** [[functional-decomposition]] là lý thuyết mà PDP, ALE và [[feature-interaction|H-statistic]] đều đang ước lượng từng mảnh của nó: các tác động chính và các số hạng tương tác.<br><span class="en">**Decomposition chain.** [[functional-decomposition]] is the theory that PDP, ALE and the [[feature-interaction|H-statistic]] are all estimating pieces of: main effects and interaction terms.</span>
- **Chuỗi phân bổ.** [[shapley-values]] đưa ra định nghĩa ([[shapley-axioms]]); [[shap]] đưa ra các bộ ước lượng nhanh. KernelSHAP theo đúng nghĩa đen là hồi quy tuyến tính có trọng số của LIME với một kernel suy ra từ Shapley, đó là lý do [[lime]] và SHAP nên được đặt cạnh nhau.<br><span class="en">**Attribution chain.** [[shapley-values]] give the definition (the [[shapley-axioms]]); [[shap]] gives fast estimators. KernelSHAP is literally LIME's weighted linear regression with a Shapley-derived kernel, which is why [[lime]] and SHAP belong side by side.</span>
- **Cặp mô hình thay thế.** [[lime]] là một mô hình thay thế cục bộ, [[surrogate-models]] là phiên bản toàn cục. Cả hai đều phải hỏi trước một câu: mô hình thay thế có thực sự khớp với hộp đen không ([[fidelity]])?<br><span class="en">**Surrogate pair.** [[lime]] is a local surrogate, [[surrogate-models]] is the global version. Both ask one question first: does the surrogate actually match the black box ([[fidelity]])?</span>
- **Cặp tầm quan trọng.** [[permutation-feature-importance|PFI]] phá hỏng một đặc trưng trong một mô hình cố định; [[lofo-importance|LOFO]] loại bỏ nó rồi huấn luyện lại. Chúng trả lời những câu hỏi khác nhau và bất đồng nhiều nhất với các đặc trưng tương quan.<br><span class="en">**Importance pair.** [[permutation-feature-importance|PFI]] breaks a feature in a fixed model; [[lofo-importance|LOFO]] removes it and retrains. They answer different questions and disagree most for correlated features.</span>

Hai cặp "ảnh phản chiếu" dễ bị bỏ sót: [[counterfactual-explanations]] và [[adversarial-examples]] chạy cùng một phép tìm kiếm nhiễu tối thiểu (một bên để giúp con người, một bên để đánh lừa mô hình); [[prototypes-and-criticisms]] và [[influential-instances]] đều dựa trên ví dụ, nhưng bên thứ nhất mô tả phân phối dữ liệu, còn bên thứ hai đo lường mỗi điểm huấn luyện đã tác động gì lên mô hình.<br><span class="en">Two "mirror" pairs that are easy to miss: [[counterfactual-explanations]] and [[adversarial-examples]] run the same minimal-perturbation search (one to help a person, one to fool the model); [[prototypes-and-criticisms]] and [[influential-instances]] are both example-based, but the first describes the data distribution, the second measures what each training point did to the model.</span>

---<br><span class="en">---</span>

## 3. Câu hỏi → phương pháp - <span class="en">3. Question → method</span>

| Tôi muốn biết…<br><span class="en">I want to know…</span> | Bắt đầu với<br><span class="en">Start with</span> | Sau đó kiểm tra bằng<br><span class="en">Then check with</span> |
|---|---|---|
| Những đặc trưng nào quan trọng nhất xét tổng thể?<br><span class="en">Which features matter most overall?</span> | [[permutation-feature-importance]]<br><span class="en">[[permutation-feature-importance]]</span> | [[lofo-importance]], tầm quan trọng SHAP ([[shap]])<br><span class="en">[[lofo-importance]], SHAP importance ([[shap]])</span> |
| Trung bình thì đặc trưng X thay đổi dự đoán như thế nào?<br><span class="en">How does feature X change the prediction on average?</span> | [[accumulated-local-effects]] nếu các đặc trưng tương quan, nếu không thì [[partial-dependence-plot]]<br><span class="en">[[accumulated-local-effects]] if features correlate, else [[partial-dependence-plot]]</span> | [[individual-conditional-expectation]] để xem tính không đồng nhất (heterogeneity)<br><span class="en">[[individual-conditional-expectation]] for heterogeneity</span> |
| Tác động của X có khác nhau giữa các quan sát không?<br><span class="en">Does the effect of X differ across instances?</span> | [[individual-conditional-expectation]]<br><span class="en">[[individual-conditional-expectation]]</span> | [[feature-interaction]]<br><span class="en">[[feature-interaction]]</span> |
| Hai đặc trưng có tương tác với nhau không, và mạnh đến mức nào?<br><span class="en">Do two features interact, and how strongly?</span> | [[feature-interaction]] (thống kê H)<br><span class="en">[[feature-interaction]] (H-statistic)</span> | PDP/ALE 2 chiều, [[functional-decomposition]]<br><span class="en">2D PDP/ALE, [[functional-decomposition]]</span> |
| Vì sao mô hình dự đoán *giá trị này* cho *trường hợp này*?<br><span class="en">Why did the model predict *this* value for *this* case?</span> | [[shap]] / [[shapley-values]]<br><span class="en">[[shap]] / [[shapley-values]]</span> | [[lime]], [[ceteris-paribus]]<br><span class="en">[[lime]], [[ceteris-paribus]]</span> |
| Cần thay đổi điều gì để có một kết quả (outcome) khác?<br><span class="en">What would need to change to get a different outcome?</span> | [[counterfactual-explanations]]<br><span class="en">[[counterfactual-explanations]]</span> | các ràng buộc [[recourse]]<br><span class="en">[[recourse]] constraints</span> |
| Trong những điều kiện nào thì dự đoán này bị "khoá chặt"?<br><span class="en">Under what conditions is this prediction "locked in"?</span> | [[anchors]]<br><span class="en">[[anchors]]</span> | [[decision-rules]]<br><span class="en">[[decision-rules]]</span> |
| Tôi có thể thay thế hộp đen bằng thứ gì đó đọc hiểu được không?<br><span class="en">Can I replace the black box with something readable?</span> | [[surrogate-models]]<br><span class="en">[[surrogate-models]]</span> | [[decision-tree]], [[rulefit]]<br><span class="en">[[decision-tree]], [[rulefit]]</span> |
| Tôi có thể tránh hẳn hộp đen không?<br><span class="en">Can I avoid the black box altogether?</span> | [[linear-regression]], [[glm-gam]], [[decision-rules]], [[rulefit]]<br><span class="en">[[linear-regression]], [[glm-gam]], [[decision-rules]], [[rulefit]]</span> | so sánh độ chính xác với hộp đen<br><span class="en">compare accuracy against the black box</span> |
| Các điểm dữ liệu (data point) điển hình so với bất thường trông như thế nào?<br><span class="en">What do typical vs. unusual data points look like?</span> | [[prototypes-and-criticisms]]<br><span class="en">[[prototypes-and-criticisms]]</span> | [[influential-instances]]<br><span class="en">[[influential-instances]]</span> |
| Những điểm huấn luyện nào đã dẫn dắt một dự đoán hoặc mô hình?<br><span class="en">Which training points drove a prediction or the model?</span> | [[influential-instances]]<br><span class="en">[[influential-instances]]</span> |  |
| Một mạng nơ-ron đã học được gì ở bên trong?<br><span class="en">What has a neural network learned internally?</span> | [[learned-features]]<br><span class="en">[[learned-features]]</span> | [[detecting-concepts]]<br><span class="en">[[detecting-concepts]]</span> |
| Những điểm ảnh nào quan trọng cho một dự đoán trên ảnh?<br><span class="en">Which pixels mattered for an image prediction?</span> | [[saliency-maps]]<br><span class="en">[[saliency-maps]]</span> | kiểm tra tính hợp lý (sanity check); [[shap]] cho ảnh<br><span class="en">sanity checks; [[shap]] for images</span> |
| Mô hình bền vững đến mức nào trước những thao túng nhỏ xíu?<br><span class="en">How robust is the model to tiny manipulations?</span> | [[adversarial-examples]]<br><span class="en">[[adversarial-examples]]</span> |  |

**Theo mục tiêu** ([[goals-of-interpretability]]): để *biện minh* cho một quyết định hệ trọng, nên ưu tiên các mô hình diễn giải được ngay từ thiết kế hoặc các phương pháp không có thêm tầng xấp xỉ ([[ceteris-paribus]], [[counterfactual-explanations]]); để *cải thiện* một mô hình, dùng các phương pháp toàn cục ([[permutation-feature-importance]], [[lofo-importance]], [[accumulated-local-effects]]) kèm theo việc xem xét cục bộ các sai số (error) tệ nhất; để *khám phá* điều gì đó về thế giới, bất kỳ phương pháp nào cũng chỉ có ích nếu mô hình tốt và bạn có thể lập luận rằng cấu trúc của nó phản ánh dữ liệu (xem [[rashomon-effect]]).<br><span class="en">**By goal** ([[goals-of-interpretability]]): to *justify* a high-stakes decision, prefer by-design models or methods with no extra approximation layer ([[ceteris-paribus]], [[counterfactual-explanations]]); to *improve* a model, global methods ([[permutation-feature-importance]], [[lofo-importance]], [[accumulated-local-effects]]) plus local looks at the worst errors; to *discover* something about the world, any method only helps if the model is good and you can argue its structure reflects the data (see [[rashomon-effect]]).</span>

---<br><span class="en">---</span>

## 4. Các kiểu thất bại chung - <span class="en">4. Shared failure modes</span>

Cùng vài điểm yếu lặp lại qua các chương. Nắm chúng một lần sẽ đỡ phải phát hiện lại cho từng phương pháp.<br><span class="en">The same few weak spots recur across chapters. Knowing them once saves rediscovering them per method.</span>

| Kiểu thất bại<br><span class="en">Failure mode</span> | Các phương pháp bị ảnh hưởng<br><span class="en">Methods exposed</span> | Cách giảm thiểu trong sách<br><span class="en">Mitigation in the book</span> |
|---|---|---|
| **Đặc trưng tương quan → điểm dữ liệu phi thực tế** (ngoại suy)<br><span class="en">**Correlated features → unrealistic data points** (extrapolation)</span> | [[partial-dependence-plot]], [[individual-conditional-expectation]], [[ceteris-paribus]], [[permutation-feature-importance]], [[shapley-values]]/[[shap]] theo phân phối biên, lấy mẫu (sampling) trong [[lime]]<br><span class="en">[[partial-dependence-plot]], [[individual-conditional-expectation]], [[ceteris-paribus]], [[permutation-feature-importance]], marginal [[shapley-values]]/[[shap]], [[lime]] sampling</span> | [[accumulated-local-effects]], các biến thể có điều kiện, [[lofo-importance]]<br><span class="en">[[accumulated-local-effects]], conditional variants, [[lofo-importance]]</span> |
| **Giá trị trung bình che giấu tính không đồng nhất**<br><span class="en">**Averages hide heterogeneity**</span> | [[partial-dependence-plot]], các điểm số tầm quan trọng toàn cục<br><span class="en">[[partial-dependence-plot]], global importance scores</span> | [[individual-conditional-expectation]], [[feature-interaction]], các phiên bản theo nhóm/theo vùng<br><span class="en">[[individual-conditional-expectation]], [[feature-interaction]], group-wise/regional versions</span> |
| **Lựa chọn tham chiếu/đường cơ sở làm thay đổi câu trả lời**<br><span class="en">**Reference/baseline choice changes the answer**</span> | [[shapley-values]], [[shap]], [[lime]], [[saliency-maps]]<br><span class="en">[[shapley-values]], [[shap]], [[lime]], [[saliency-maps]]</span> | nêu rõ dữ liệu nền; so sánh các đường cơ sở<br><span class="en">state the background data explicitly; compare baselines</span> |
| **Không ổn định / tính ngẫu nhiên**<br><span class="en">**Instability / randomness**</span> | [[lime]], [[permutation-feature-importance]], [[decision-tree]], [[feature-interaction]]<br><span class="en">[[lime]], [[permutation-feature-importance]], [[decision-tree]], [[feature-interaction]]</span> | lặp lại và báo cáo độ phân tán<br><span class="en">repeat and report spread</span> |
| **Lời giải thích ≠ mô hình** (tầng xấp xỉ)<br><span class="en">**Explanation ≠ model** (approximation layer)</span> | [[lime]], [[surrogate-models]], các bộ ước lượng [[shap]], [[saliency-maps]]<br><span class="en">[[lime]], [[surrogate-models]], [[shap]] estimators, [[saliency-maps]]</span> | đo [[fidelity]]; kiểm tra tính hợp lý<br><span class="en">measure [[fidelity]]; sanity checks</span> |
| **Nhiều câu trả lời hợp lệ ngang nhau**<br><span class="en">**Many equally valid answers**</span> | [[counterfactual-explanations]], các mô hình tốt ngang nhau ([[rashomon-effect]])<br><span class="en">[[counterfactual-explanations]], equally good models ([[rashomon-effect]])</span> | báo cáo nhiều kết quả; chọn theo tính hợp lý/[[sparsity]]<br><span class="en">report several; pick by plausibility/[[sparsity]]</span> |
| **Tính dễ đọc giảm dần theo kích thước**<br><span class="en">**Readability decays with size**</span> | độ sâu của [[decision-tree]], số lượng [[decision-rules]], [[rulefit]], các số hạng [[glm-gam]]<br><span class="en">[[decision-tree]] depth, [[decision-rules]] count, [[rulefit]], [[glm-gam]] terms</span> | ràng buộc [[sparsity]], Lasso, tiên nghiệm ưu tiên danh sách ngắn<br><span class="en">[[sparsity]] constraints, Lasso, short-list priors</span> |

---<br><span class="en">---</span>

## 5. Lời giải thích trông như thế nào - <span class="en">5. What the explanation looks like</span>

| Dạng đầu ra<br><span class="en">Output shape</span> | Phương pháp<br><span class="en">Methods</span> |
|---|---|
| Một con số cho mỗi đặc trưng<br><span class="en">One number per feature</span> | trọng số của [[linear-regression]], tỷ số odds (odds ratio) của [[logistic-regression]], [[shapley-values]], [[shap]], [[lime]], [[permutation-feature-importance]], [[lofo-importance]], thống kê H ([[feature-interaction]])<br><span class="en">[[linear-regression]] weights, [[logistic-regression]] odds ratios, [[shapley-values]], [[shap]], [[lime]], [[permutation-feature-importance]], [[lofo-importance]], H-statistic ([[feature-interaction]])</span> |
| Đường cong cho mỗi đặc trưng<br><span class="en">Curve per feature</span> | [[ceteris-paribus]], [[individual-conditional-expectation]], [[partial-dependence-plot]], [[accumulated-local-effects]], các số hạng trơn của GAM ([[glm-gam]])<br><span class="en">[[ceteris-paribus]], [[individual-conditional-expectation]], [[partial-dependence-plot]], [[accumulated-local-effects]], GAM smooth terms ([[glm-gam]])</span> |
| (Các) luật<br><span class="en">Rule(s)</span> | đường đi trong [[decision-tree]], [[decision-rules]], [[rulefit]], [[anchors]]<br><span class="en">[[decision-tree]] paths, [[decision-rules]], [[rulefit]], [[anchors]]</span> |
| (Các) điểm dữ liệu<br><span class="en">Data point(s)</span> | [[counterfactual-explanations]], [[prototypes-and-criticisms]], [[influential-instances]], [[adversarial-examples]]<br><span class="en">[[counterfactual-explanations]], [[prototypes-and-criticisms]], [[influential-instances]], [[adversarial-examples]]</span> |
| Cả một mô hình đơn giản hơn<br><span class="en">A whole simpler model</span> | [[surrogate-models]], [[lime]] (cục bộ)<br><span class="en">[[surrogate-models]], [[lime]] (locally)</span> |
| Ảnh / bản đồ nhiệt<br><span class="en">Image / heatmap</span> | [[saliency-maps]], [[learned-features]]<br><span class="en">[[saliency-maps]], [[learned-features]]</span> |
| Điểm số khái niệm<br><span class="en">Concept score</span> | [[detecting-concepts]]<br><span class="en">[[detecting-concepts]]</span> |

Các tính chất của một lời giải thích tốt ở Ch. 2 ([[interpretability]]) ưu tiên những đầu ra ngắn gọn, mang tính tương phản. Đó là lý do các luật, lời giải thích phản thực và một vài con số về đặc trưng thường dễ được [[stakeholder|stakeholders]] không chuyên về kỹ thuật tiếp nhận hơn so với đường cong hay bản đồ nhiệt.<br><span class="en">Ch. 2's properties of a good explanation ([[interpretability]]) favor short, contrastive outputs. That is why rules, counterfactuals and a handful of feature numbers tend to land better with non-technical [[stakeholder|stakeholders]] than curves or heatmaps.</span>

---<br><span class="en">---</span>

## Liên quan - <span class="en">Related</span>

- [[methods-overview]] — hệ phân loại của Ch. 4 mà bản đồ này lấp đầy<br><span class="en">[[methods-overview]] — the Ch. 4 taxonomy this map fills in</span>
- [[goals-of-interpretability]] — bộ lọc cải thiện/biện minh/khám phá dùng ở §3<br><span class="en">[[goals-of-interpretability]] — the improve/justify/discover filter used in §3</span>
- [[evaluation]] — cách đánh giá lời giải thích của một phương pháp đã chọn có tốt hay không<br><span class="en">[[evaluation]] — how to judge whether a chosen method's explanation is any good</span>
- [[interpretability]] — điều gì làm cho một lời giải thích thân thiện với con người (§5)<br><span class="en">[[interpretability]] — what makes an explanation human-friendly (§5)</span>
- [[black-box]], [[fidelity]], [[rashomon-effect]] — các thuật ngữ xuyên suốt mà bản đồ dựa vào<br><span class="en">[[black-box]], [[fidelity]], [[rashomon-effect]] — the cross-cutting terms the map relies on</span>
- [[lime-vs-shap]], [[pdp-ice-ale]], [[feature-importance-methods]], [[counterfactuals-vs-anchors]] — các trang so sánh cho những cặp phương pháp gần nhau nhất trên bản đồ này<br><span class="en">[[lime-vs-shap]], [[pdp-ice-ale]], [[feature-importance-methods]], [[counterfactuals-vs-anchors]] — comparison pages for the closest method pairs on this map</span>
- [[about-the-book]] — mô tả phạm vi/cấu trúc của chính cuốn sách mà bản đồ này lấp đầy bằng chi tiết về phương pháp<br><span class="en">[[about-the-book]] — the book's own scope/structure description that this map fills in with method detail</span>
