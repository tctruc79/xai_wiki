---
title: "PDP, ICE và ALE"
category: comparisons
status: fleshed-out
tags: [comparison, global-agnostic, feature-effects, correlation, visualization]
updated: 2026-12-02
lang: vi
---

# PDP, ICE và ALE - <span class="en">PDP vs ICE vs ALE</span>

Nguồn: Ch. 12, 13, 19, 20 của sách ([raw Ch. 12](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch12), [raw Ch. 13](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch13), [raw Ch. 19](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch19), [raw Ch. 20](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch20))<br><span class="en">Sources: Ch. 12, 13, 19, 20 of the book ([raw Ch. 12](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch12), [raw Ch. 13](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch13), [raw Ch. 19](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch19), [raw Ch. 20](https://claude.ai/artifact/AitB14PyvxhxRkF4BU2UPZ#ch20))</span>

Ba cách trả lời câu hỏi "dự đoán thay đổi thế nào khi đặc trưng $x_j$ thay đổi?" Chúng tạo thành một họ: [[ceteris-paribus]] thay đổi một đặc trưng cho một quan sát; [[individual-conditional-expectation]] (kỳ vọng có điều kiện cá thể – ICE) vẽ đường đó cho mọi quan sát; [[partial-dependence-plot]] (biểu đồ phụ thuộc riêng phần – PDP) lấy trung bình các đường ICE; còn [[accumulated-local-effects]] (hiệu ứng cục bộ tích lũy – ALE) thay trung bình của các dự đoán bằng trung bình tích lũy của các *hiệu số* cục bộ để đứng vững trước các đặc trưng tương quan.<br><span class="en">Three ways to answer "how does the prediction change as feature $x_j$ changes?" They form a family: [[ceteris-paribus]] varies one feature for one instance; [[individual-conditional-expectation]] (ICE) draws that curve for every instance; [[partial-dependence-plot]] (PDP) averages the ICE curves; and [[accumulated-local-effects]] (ALE) replaces the average of predictions with an accumulated average of local *differences* to survive correlated features.</span>

## Nhìn tổng quan - <span class="en">At a glance</span>

|  | ICE (Ch. 13)<br><span class="en">ICE (Ch. 13)</span> | PDP (Ch. 19)<br><span class="en">PDP (Ch. 19)</span> | ALE (Ch. 20)<br><span class="en">ALE (Ch. 20)</span> |
|---|---|---|---|
| Phạm vi<br><span class="en">Scope</span> | một đường cho mỗi quan sát (cục bộ, hiển thị cùng nhau)<br><span class="en">one curve per instance (local, shown together)</span> | trung bình toàn cục<br><span class="en">global average</span> | trung bình toàn cục<br><span class="en">global average</span> |
| Lấy trung bình cái gì<br><span class="en">What is averaged</span> | không gì cả — hiển thị mọi đường<br><span class="en">nothing — every curve shown</span> | các dự đoán, theo phân phối **biên** của các đặc trưng còn lại<br><span class="en">predictions, over the **marginal** distribution of the other features</span> | **hiệu số** của các dự đoán trong những khoảng nhỏ, theo phân phối **có điều kiện**<br><span class="en">**differences** in predictions within small intervals, over the **conditional** distribution</span> |
| Đặc trưng tương quan<br><span class="en">Correlated features</span> | các điểm phi thực tế nằm ngoài dữ liệu<br><span class="en">unrealistic points off the data</span> | bị thiên lệch: lấy trung bình trên những tổ hợp không thể có<br><span class="en">biased: averages over impossible combinations</span> | được thiết kế để xử lý điều này<br><span class="en">built to handle it</span> |
| Thể hiện tính không đồng nhất / tương tác<br><span class="en">Shows heterogeneity / interactions</span> | có — các đường cắt nhau hoặc xòe ra<br><span class="en">yes — crossing or fanning curves</span> | không — các tác động ngược chiều triệt tiêu nhau<br><span class="en">no — opposite effects cancel</span> | không (không có bản tương tự ICE); ALE 2D cho thấy tương tác thuần<br><span class="en">no (no ICE analogue); 2D ALE shows pure interaction</span> |
| Trục tung<br><span class="en">Y-axis</span> | giá trị dự đoán<br><span class="en">predicted value</span> | giá trị dự đoán<br><span class="en">predicted value</span> | tác động được căn giữa tại 0 (chênh lệch so với dự đoán trung bình)<br><span class="en">effect centered at zero (difference from mean prediction)</span> |
| Số đặc trưng mỗi biểu đồ<br><span class="en">Features per plot</span> | một<br><span class="en">one</span> | một hoặc hai<br><span class="en">one or two</span> | một hoặc hai<br><span class="en">one or two</span> |
| Chi phí<br><span class="en">Cost</span> | $n \times$ dự đoán trên lưới<br><span class="en">$n \times$ grid predictions</span> | $n \times$ dự đoán trên lưới<br><span class="en">$n \times$ grid predictions</span> | hai dự đoán cho mỗi quan sát (hai đầu khoảng): $O(n)$, nhanh hơn<br><span class="en">two predictions per instance (interval edges): $O(n)$, faster</span> |
| Cách đọc<br><span class="en">Reading</span> | "với quan sát này, nếu $x_j$ bằng $v$…"<br><span class="en">"for this instance, if $x_j$ were $v$…"</span> | "trung bình, nếu mọi người đều có $x_j = v$…"<br><span class="en">"on average, if everyone had $x_j = v$…"</span> | "trong cửa sổ này của $x_j$, dự đoán thay đổi một lượng…"<br><span class="en">"within this window of $x_j$, predictions change by…"</span> |
| Cộng lại thành mô hình<br><span class="en">Adds up to the model</span> | không<br><span class="en">no</span> | không (PDP 2D chứa cả các tác động 1D)<br><span class="en">no (2D PDP includes the 1D effects)</span> | có: các thành phần ALE tạo thành một [[functional-decomposition]]<br><span class="en">yes: ALE terms form a [[functional-decomposition]]</span> |

## Vì sao vấn đề tương quan quyết định hầu hết các trường hợp - <span class="en">Why the correlation problem decides most cases</span>

PDP đặt $x_j$ bằng một giá trị trên lưới cho *mọi* quan sát và giữ nguyên giá trị của các đặc trưng khác. Nếu $x_j$ tương quan với các đặc trưng khác, nhiều hàng như vậy là không thể có — người cao 2 mét nặng 50 kg ở Ch. 19, ngôi nhà 30 m² có 10 phòng ở Ch. 20. Đầu ra của mô hình trên những hàng đó là ngoại suy, và PDP đưa nó vào phép trung bình. ICE thừa hưởng cùng vấn đề, theo từng đường.<br><span class="en">The PDP sets $x_j$ to a grid value for *every* instance and keeps the others' values. If $x_j$ is correlated with other features, many of those rows are impossible — Ch. 19's 2-meter person weighing 50 kg, Ch. 20's 30 m² house with 10 rooms. The model's output on such rows is extrapolation, and the PDP averages it in. ICE inherits the same issue curve by curve.</span>

Một cách sửa hiển nhiên — chỉ lấy trung bình trên các quan sát có $x_j$ gần $v$ (M-plot, Ch. 20) — loại được các hàng không thể có nhưng lại trộn vào tác động của mọi đặc trưng tương quan. ALE lấy hiệu số trong một khoảng hẹp cho chính những quan sát nằm trong khoảng đó; các đặc trưng tương quan gần như cố định bên trong cửa sổ và triệt tiêu nhau.<br><span class="en">An obvious fix — average only over instances whose $x_j$ is near $v$ (the M-plot, Ch. 20) — removes the impossible rows but mixes in the effect of every correlated feature. ALE takes differences within a narrow interval for the instances actually in that interval; the correlated features stay roughly fixed inside the window and cancel out.</span>

## Khi nào dùng cái nào - <span class="en">When to use which</span>

Quy tắc kinh nghiệm của cuốn sách (Ch. 20), được mở rộng:<br><span class="en">The book's rule of thumb (Ch. 20), extended:</span>

| Tình huống<br><span class="en">Situation</span> | Dùng<br><span class="en">Use</span> |
|---|---|
| Các đặc trưng gần như độc lập<br><span class="en">Features roughly independent</span> | PDP, chồng thêm các đường ICE<br><span class="en">PDP, with ICE curves overlaid</span> |
| Nghi ngờ tác động không đồng nhất / tương tác<br><span class="en">Suspect heterogeneous effects / interactions</span> | ICE (ICE căn giữa để dễ so sánh), hoặc PDP tách theo nhóm con<br><span class="en">ICE (centered ICE for easier comparison), or PDP split by subgroup</span> |
| Các đặc trưng tương quan<br><span class="en">Features correlated</span> | ALE; vẽ thêm PDP — nếu hai biểu đồ khớp nhau thì báo cáo PDP đơn giản hơn; nếu chúng khác nhau thì tin ALE<br><span class="en">ALE; also draw the PDP — if they agree, report the simpler PDP; if they disagree, trust ALE</span> |
| Cần giải thích một quan sát<br><span class="en">Need to explain one instance</span> | ceteris paribus / một đường ICE<br><span class="en">ceteris paribus / one ICE curve</span> |
| Muốn các tác động cộng lại thành dự đoán<br><span class="en">Want effects that sum back to the prediction</span> | ALE ([[functional-decomposition]])<br><span class="en">ALE ([[functional-decomposition]])</span> |
| Muốn có tác động cùng độ phân tán giữa các quan sát từ một nguồn<br><span class="en">Want effect plus spread across instances from one source</span> | biểu đồ phụ thuộc SHAP ([[shap]])<br><span class="en">SHAP dependence plot ([[shap]])</span> |

## Cạm bẫy chung - <span class="en">Shared pitfalls</span>

- **Vùng thưa dữ liệu.** Cả ba đều vẽ một đường trơn đi qua những vùng có ít dữ liệu; hãy hiển thị rug plot hoặc histogram của $x_j$ và đừng đọc đường cong ở nơi không có dữ liệu hỗ trợ.<br><span class="en">**Sparse regions.** All three draw a smooth line through areas with little data; show a rug or histogram of $x_j$ and don't read the curve where there is no support.</span>
- **Mô hình ≠ thế giới.** Các đường cong mô tả mô hình. Ch. 19 cho phép đọc PDP theo nghĩa nhân quả *đối với mô hình*, không phải đối với quá trình sinh dữ liệu.<br><span class="en">**Model ≠ world.** The curves describe the model. Ch. 19 grants PDP a causal reading *for the model*, not for the data-generating process.</span>
- **ALE có những cái bẫy riêng**: số khoảng là sự đánh đổi giữa răng cưa và làm trơn quá mức; di chuyển dọc đường cong không phải là "thay đổi một quan sát"; ALE 2D chỉ cho thấy phần tương tác bổ sung, không phải tổng tác động.<br><span class="en">**ALE has its own traps**: interval count trades jaggedness against oversmoothing; moving along the curve is not "changing one instance"; 2D ALE shows only the extra interaction, not the total effect.</span>
- **Tương quan mạnh vẫn là tương quan mạnh**: ngay cả ALE không thiên lệch cũng không thể làm cho "thay đổi $x_1$ trong khi giữ $x_2$ cố định" có nghĩa nếu hai đặc trưng luôn đi cùng nhau.<br><span class="en">**Strong correlation remains strong correlation**: even an unbiased ALE can't make "change $x_1$ while holding $x_2$ fixed" meaningful if the two always move together.</span>

## Liên quan - <span class="en">Related</span>

- [[ceteris-paribus]]<br><span class="en">[[ceteris-paribus]]</span>
- [[individual-conditional-expectation]]<br><span class="en">[[individual-conditional-expectation]]</span>
- [[partial-dependence-plot]]<br><span class="en">[[partial-dependence-plot]]</span>
- [[accumulated-local-effects]]<br><span class="en">[[accumulated-local-effects]]</span>
- [[functional-decomposition]]<br><span class="en">[[functional-decomposition]]</span>
- [[feature-interaction]]<br><span class="en">[[feature-interaction]]</span>
- [[shap]]<br><span class="en">[[shap]]</span>
- [[feature-importance-methods]]<br><span class="en">[[feature-importance-methods]]</span>
- [[method-map]]<br><span class="en">[[method-map]]</span>
