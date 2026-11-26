# Bài 12: Bội chung. Bội chung nhỏ nhất  (Chương II. Tính chia hết trong tập hợp các số tự nhiên, trang 49–53)  —  Trạng thái: ĐÃ CÓ

> Tài liệu riêng của thầy, không dán nguyên văn lời giải cho học sinh.
> Đã có đầy đủ các mục theo mẫu. Đáp số đã tính và kiểm tra lại.

## Yêu cầu cần đạt (theo sách)
- Khái niệm, thuật ngữ: bội chung, bội chung nhỏ nhất.
- Tìm bội chung, bội chung nhỏ nhất của hai hoặc ba số tự nhiên.
- Sử dụng bội chung nhỏ nhất để quy đồng mẫu các phân số và cộng, trừ phân số.

## Các điểm cần ghi nhớ (5 điểm) – dùng cho Giai đoạn 1

### Điểm 1: Bội chung, bội chung nhỏ nhất; kí hiệu BC, BCNN
- **Chuẩn sách (tr. 49):** Bội chung của hai hay nhiều số là bội của tất cả các số đó. Bội chung nhỏ nhất của hai hay nhiều số là số nhỏ nhất **khác 0** trong tập hợp các bội chung của các số đó. Kí hiệu BC(a, b), BCNN(a, b). Chú ý: ta chỉ xét bội chung của các số khác 0. x ∈ BC(a, b) nếu x ⋮ a, x ⋮ b. Vd BC(4, 6) = {0; 12; 24; …}, BCNN(4, 6) = 12.
- **Câu gợi nhắc:** HĐ1–3: "Viết B(6), B(9). Số nào có mặt ở cả hai? Số nhỏ nhất khác 0 là số nào?"
- **Lưu ý (câu bẫy):** "BCNN(4, 6) = 0 vì 0 là bội chung nhỏ nhất, đúng không?" → Sai, BCNN là số nhỏ nhất **khác 0**. Lẫn ước chung với bội chung: bội chung thì ≥ các số đã cho, ước chung thì ≤.
- **Suy luận:** Tình huống mở đầu: gói 4 đĩa, gói 6 cốc, muốn số đĩa bằng số cốc và ít nhất → BCNN(4, 6) = 12 cái, tức 3 gói đĩa và 2 gói cốc. "BC(a, b) có hữu hạn hay vô số phần tử?" → vô số.

### Điểm 2: Trường hợp đặc biệt: a ⋮ b thì BCNN(a, b) = a; BCNN với 1
- **Chuẩn sách (tr. 50, Nhận xét):** Trong các số đã cho, nếu số lớn nhất là bội của các số còn lại thì BCNN của các số đã cho chính là số lớn nhất đó: nếu a ⋮ b thì BCNN(a, b) = a. Mọi số tự nhiên đều là bội của 1, do đó với mọi a, b khác 0: BCNN(a, 1) = a; BCNN(a, b, 1) = BCNN(a, b).
- **Câu gợi nhắc:** "BCNN(7, 21) = ? Có cần liệt kê bội không?" → 21 ⋮ 7 nên = 21.
- **Lưu ý (câu bẫy):** Câu ? "BCNN(36, 9) = ?" → 36. Luyện tập 1b: BCNN(8; 9; 72) = 72 (72 chia hết cho 8 và 9).
- **Suy luận:** So với Bài 11: a ⋮ b thì ƯCLN là số **nhỏ** (b), BCNN là số **lớn** (a).

### Điểm 3: Tìm BCNN bằng cách phân tích ra thừa số nguyên tố (3 bước)
- **Chuẩn sách (tr. 51):** Các bước tìm BCNN của hai hay nhiều số lớn hơn 1: (1) Phân tích mỗi số ra thừa số nguyên tố; (2) Chọn ra các thừa số nguyên tố **chung và riêng**; (3) Lập tích các thừa số đã chọn, mỗi thừa số lấy với **số mũ lớn nhất**. Tích đó là BCNN cần tìm. Vd 75 = 3 · 5², 90 = 2 · 3² · 5 → BCNN(75, 90) = 2 · 3² · 5² = 450.
- **Câu gợi nhắc:** "So với ƯCLN thì khác ở bước 2 và bước 3 thế nào?"
- **Lưu ý (câu bẫy):** Bảng đối chiếu hay nhầm: ƯCLN = chung, mũ nhỏ nhất; BCNN = chung **và riêng**, mũ **lớn nhất**. Kiểm tra: BCNN(9, 15), 9 = 3², 15 = 3 · 5 → 3² · 5 = 45 (không phải 3 · 5 = 15).
- **Suy luận:** "Nếu hai số nguyên tố cùng nhau (vd 8 và 9) thì BCNN bằng gì?" → bằng tích của chúng: 72.

### Điểm 4: Tìm bội chung thông qua BCNN
- **Chuẩn sách (tr. 51):** Để tìm bội chung của các số đã cho: (1) Tìm BCNN của các số; (2) Tìm các bội của BCNN đó. Vd BCNN(18, 24, 40) = 360 → BC = {0; 360; 720; 1 080; …}; bội chung nhỏ hơn 900 là 0; 360; 720.
- **Câu gợi nhắc:** "BCNN(8, 6) = 24. Các bội chung nhỏ hơn 100 của 8 và 6?" → 0; 24; 48; 72; 96.
- **Lưu ý (câu bẫy):** Hay quên số 0 trong BC, hoặc lấy quá giới hạn đề cho.
- **Suy luận:** Bài "số học sinh từ 30 đến 40, xếp 3, 4, 9 hàng đều vừa đủ" (2.40): số học sinh ∈ BC(3, 4, 9) = B(36), trong khoảng 30–40 → 36. Dạng "trong khoảng" thì tìm BC rồi chọn số thoả điều kiện.

### Điểm 5: Dùng BCNN làm mẫu chung để quy đồng, cộng, trừ phân số
- **Chuẩn sách (tr. 52):** Để quy đồng mẫu hai phân số a/b và c/d, ta phải tìm mẫu chung của hai phân số đó; thông thường ta nên chọn mẫu chung là BCNN của hai mẫu. Vd BCNN(8, 12) = 24: 5/8 = 15/24, 7/12 = 14/24. Có thể chọn một bội chung khác 0 bất kì của các mẫu làm mẫu chung, tuy nhiên người ta thường lấy BCNN (bên lề).
- **Câu gợi nhắc:** "1/4 + 1/6: mẫu chung nhỏ nhất là bao nhiêu? Mỗi phân số nhân tử và mẫu với số nào?"
- **Lưu ý (câu bẫy):** "1/4 + 1/6 = 2/10 đúng không?" → Sai, không được cộng mẫu với mẫu; phải quy đồng: 3/12 + 2/12 = 5/12. Lỗi khác: nhân mẫu mà quên nhân tử.
- **Suy luận:** "Lấy mẫu chung 4 · 6 = 24 có được không? Vì sao người ta thích BCNN hơn?" → được, nhưng số lớn hơn, sau phải rút gọn; BCNN cho số nhỏ nhất, tính gọn hơn.

**Tóm tắt một câu cả bài:** BC là tập các bội của tất cả các số, BCNN là số nhỏ nhất khác 0 trong đó; tìm BCNN: phân tích, chọn thừa số chung và riêng, lấy số mũ lớn nhất; BC là các bội của BCNN; quy đồng mẫu phân số thì lấy BCNN của các mẫu làm mẫu chung.

> Em có biết (tr. 53): lịch can chi lặp lại sau 60 năm = BCNN(10, 12).

## Tình huống mở đầu (trong sách)
- Mai mua đĩa giấy (gói 4 cái) và cốc giấy (gói 6 cái), muốn số đĩa bằng số cốc, mua ít nhất mấy gói mỗi loại? (Ví dụ 2: BCNN(4, 6) = 12 → **3 gói đĩa, 2 gói cốc**.)
- Câu hỏi khởi động thầy dùng: "Em tập bóng đá 3 ngày một lần, bạn em tập 4 ngày một lần. Hôm nay cùng tập. Bao lâu nữa hai bạn lại cùng tập?"

## Kiến thức trọng tâm

### Phần 1: Bội chung và bội chung nhỏ nhất (tr. 49–50)
- **HĐ1:** B(6) = {0; 6; 12; 18; 24; 30; 36; …}; B(9) = {0; 9; 18; 27; 36; …}. **HĐ2:** BC(6, 9) = {0; 18; 36; …}. **HĐ3:** số nhỏ nhất khác 0 là 18.
- **Định nghĩa** BC, BCNN (nhỏ nhất **khác 0**); chỉ xét bội chung của các số khác 0. Ví dụ 1: BC(4, 6) = {0; 12; 24; …}, BCNN(4, 6) = 12.
- **Trường hợp đặc biệt:** BCNN(7, 21) = 21 (21 ⋮ 7). a ⋮ b ⇒ BCNN(a, b) = a; BCNN(a, 1) = a; BCNN(a, b, 1) = BCNN(a, b).
- **Câu ?:** BCNN(36, 9) = **36**.
- **Luyện tập 1:** a) BCNN(6, 8) = **24**; b) BCNN(8; 9; 72) = **72**.
- **Vận dụng:** máy A 6 tháng, máy B 9 tháng bảo dưỡng một lần → sau ít nhất BCNN(6, 9) = **18 tháng**.

### Phần 2: Cách tìm BCNN (tr. 50–52)
- Ba bước: phân tích; chọn thừa số chung **và riêng**; lấy số mũ **lớn nhất**. Vd BCNN(75, 90) = 2 · 3² · 5² = 450.
- **Câu ?:** BCNN(9, 15) = 3² · 5 = **45**.
- **Ví dụ 3:** BCNN(18, 24, 40) = 2³ · 3² · 5 = 360.
- **Tìm BC qua BCNN:** BC = B(BCNN). **Câu ?:** BCNN(8, 6) = 24 → bội chung nhỏ hơn 100: **0; 24; 48; 72; 96**. Ví dụ 4: BC(18, 24, 40) nhỏ hơn 900: 0; 360; 720.
- **Luyện tập 2:** 15 = 3 · 5, 54 = 2 · 3³ → BCNN = 2 · 3³ · 5 = **270**; bội chung nhỏ hơn 1 000: **0; 270; 540; 810**.
- **Thử thách nhỏ:** xe 16, 34, 30 cách 15, 9, 10 phút; cùng xuất bến 10 giờ 35 → BCNN(15, 9, 10) = 90 phút. Các lần cùng xuất bến đến 22 giờ: **12 giờ 05; 13 giờ 35; 15 giờ 05; 16 giờ 35; 18 giờ 05; 19 giờ 35; 21 giờ 05**.

### Phần 3: Quy đồng mẫu các phân số (tr. 52–53)
- Chọn mẫu chung là BCNN của các mẫu (có thể chọn bội chung khác 0 bất kì, nhưng thường lấy BCNN). Vd BCNN(8, 12) = 24: 5/8 = 15/24; 7/12 = 14/24.
- **Câu ?:** BCNN(9, 15) = 45: 7/9 = **35/45**; 4/15 = **12/45**.
- **Ví dụ 5:** 3/8, 5/9, 1/6 mẫu chung 72: 27/72; 40/72; 12/72. **Ví dụ 6:** 1/4 + 1/6 = 5/12; 11/12 − 3/8 = 13/24.
- **Luyện tập 3 ①:** a) mẫu chung 60: 5/12 = **25/60**; 7/15 = **28/60**. b) mẫu chung 252: 2/7 = **72/252**; 4/9 = **112/252**; 7/12 = **147/252**.
  **②:** a) 3/8 + 5/24 = 9/24 + 5/24 = 14/24 = **7/12**. b) 7/16 − 5/12 = 21/48 − 20/48 = **1/48**.

## Bài tập cuối bài (thầy giữ)
| Bài | Đề tóm tắt | Đáp án | Các bước chính | Gợi ý bậc 1 → 3 |
|---|---|---|---|---|
| 2.36a | BC(5, 7) nhỏ hơn 200 | 0; 35; 70; 105; 140; 175 | BCNN = 35, lấy bội của 35 | 3: "Tìm BCNN trước, hay liệt kê bội của từng số?" |
| 2.36b | BC(3, 4, 10) nhỏ hơn 200 | 0; 60; 120; 180 | BCNN = 2² · 3 · 5 = 60 | 2: "BCNN(3, 4, 10) có phải 120 không?" |
| 2.37a | BCNN(2 · 3³; 3 · 5) | 2 · 3³ · 5 = 270 | Chung 3 (mũ lớn nhất 3); riêng 2, 5 | 2: "Thừa số riêng là những số nào?" |
| 2.37b | BCNN(2 · 5 · 7²; 3 · 5² · 7) | 2 · 3 · 5² · 7² = 7 350 | | |
| 2.38a | BCNN(30, 45) | 90 | 30 = 2 · 3 · 5; 45 = 3² · 5 | |
| 2.38b | BCNN(18, 27, 45) | 270 | 2 · 3³ · 5 | |
| 2.39 | a nhỏ nhất khác 0, a ⋮ 28 và a ⋮ 32 | 224 | a = BCNN(28, 32) = 2⁵ · 7 | 1: "a là bội của 28 và 32, lại nhỏ nhất khác 0, vậy a là gì?" |
| 2.40 | Xếp 3, 4, 9 hàng đều vừa đủ; 30 đến 40 học sinh | 36 | BC(3, 4, 9) = B(36) | 2: "Số học sinh chia hết cho 3, 4 và 9, vậy là gì của chúng?" |
| 2.41 | Mỗi công nhân đội I trồng 8 cây, đội II 11 cây; số cây hai đội bằng nhau, trong khoảng 100–200 | 176 cây mỗi đội | BC(8, 11) = B(88); 100 ≤ x ≤ 200 → 176 | 2: "Số cây mỗi đội chia hết cho 8 và cho 11 không?" |
| 2.42 | Cứ 2 ngày đi dạo, 7 ngày tắm; hôm nay cả hai | 14 ngày | BCNN(2, 7) = 14 | |
| 2.43a | Quy đồng 9/12 và 7/15 | 45/60 và 28/60 | BCNN(12, 15) = 60 (hoặc rút gọn 9/12 = 3/4 trước, mẫu chung vẫn 60) | 2: "Nhân tử và mẫu của 9/12 với mấy?" |
| 2.43b | Quy đồng 7/10; 3/4; 9/14 | 98/140; 105/140; 90/140 | BCNN(10, 4, 14) = 140 | |
| 2.44a | 7/11 + 5/7 | 104/77 | Mẫu chung 77: 49/77 + 55/77 | |
| 2.44b | 7/20 − 2/15 | 13/60 | Mẫu chung 60: 21/60 − 8/60 | 2: "BCNN(20, 15) bằng bao nhiêu?" |

## Bài tương tự để giải mẫu (bậc 4), đổi số so với sách
- Như 2.38: BCNN(12, 18): 12 = 2² · 3, 18 = 2 · 3² → 2² · 3² = 36.
- Như 2.40: học sinh xếp 2, 5, 6 hàng đều vừa đủ, khoảng 40–70 → BC(2, 5, 6) = B(30) → 60.
- Như 2.42: một đèn nháy 4 giây một lần, đèn kia 6 giây; cùng nháy lúc đầu → sau 12 giây.
- Như 2.44: 5/6 + 3/8 = 20/24 + 9/24 = 29/24.

## Lỗi sai thường gặp
- Lấy số mũ nhỏ nhất hoặc bỏ thừa số riêng (nhầm sang ƯCLN).
- Cho BCNN = 0; quên số 0 trong BC.
- Cộng phân số bằng cách cộng tử với tử, mẫu với mẫu; quy đồng nhân mẫu mà quên nhân tử.
- Bài thực tế "ít nhất bao lâu nữa cùng…" lại đi tìm ƯCLN.
- Thử thách giờ: cộng 90 phút sai cách đổi giờ.

## Liên hệ thực tế
- Mua hàng theo gói, lịch tập, lịch bảo dưỡng máy, xe buýt xuất bến, lịch can chi 60 năm, xếp hàng học sinh.

## Câu hỏi khảo bài / ôn tập theo mức độ (đáp án sau dấu →)
- **M1 Nhận biết**
  - Bội chung nhỏ nhất là số thế nào? → số nhỏ nhất khác 0 trong tập bội chung.
  - BCNN(5, 20) = ? → 20.
  - BCNN(9, 1) = ? → 9.
  - 0 có thuộc BC(4, 6) không? → Có.
  - Khi tìm BCNN ta chọn thừa số nào, số mũ thế nào? → chung và riêng, mũ lớn nhất.
- **M2 Thông hiểu**
  - BCNN(4, 10) → 20.
  - BCNN(12, 16) → 48.
  - BC(6, 10) nhỏ hơn 100 → 0; 30; 60; 90.
  - Quy đồng 1/6 và 3/8 → 4/24 và 9/24.
  - 2/3 + 1/4 → 11/12.
- **M3 Vận dụng**
  - BCNN(24, 36, 40) → 360.
  - Số học sinh xếp hàng 10, 12, 15 đều vừa đủ, khoảng 100–150 → 120.
  - Tìm x nhỏ nhất khác 0, x ⋮ 12, x ⋮ 18 → 36.
  - 5/12 + 7/18 → 29/36.
  - Ba bạn trực nhật cách 3, 4, 6 ngày; hôm nay cùng trực. Sau ít nhất bao nhiêu ngày lại cùng trực? → 12 ngày.
- **M4 Vận dụng cao**
  - Một số chia 3 dư 1, chia 4 dư 1, chia 5 dư 1, nhỏ nhất lớn hơn 1 → 61.
  - Số học sinh khi xếp 2, 3, 4, 5 hàng đều thừa 1 bạn, xếp 7 hàng thì vừa đủ, số học sinh dưới 400. Tìm số học sinh → 301 (x − 1 ∈ B(60) = {60; 120; …; 360}; trong các số 61; 121; 181; 241; 301; 361 chỉ có 301 ⋮ 7).
  - Hai số nguyên tố cùng nhau a, b thì BCNN(a, b) = ? → a · b.
  - ƯCLN(12, 18) · BCNN(12, 18) so với 12 · 18 → bằng nhau (6 · 36 = 216).
  - Vì sao năm Giáp Tí lặp lại sau 60 năm? → 60 = BCNN(10, 12).
