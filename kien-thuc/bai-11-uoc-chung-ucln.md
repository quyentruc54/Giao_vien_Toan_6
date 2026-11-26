# Bài 11: Ước chung. Ước chung lớn nhất  (Chương II. Tính chia hết trong tập hợp các số tự nhiên, trang 44–48)  —  Trạng thái: ĐÃ CÓ

> Tài liệu riêng của thầy, không dán nguyên văn lời giải cho học sinh.
> Đã có đầy đủ các mục theo mẫu. Đáp số đã tính và kiểm tra lại.

## Yêu cầu cần đạt (theo sách)
- Khái niệm, thuật ngữ: ước chung, ước chung lớn nhất, hai số nguyên tố cùng nhau, phân số tối giản.
- Xác định ước chung, ước chung lớn nhất của hai hoặc ba số tự nhiên đã cho.
- Nhận biết phân số tối giản.

## Các điểm cần ghi nhớ (5 điểm) – dùng cho Giai đoạn 1

### Điểm 1: Ước chung, ước chung lớn nhất; kí hiệu ƯC, ƯCLN
- **Chuẩn sách (tr. 44):** Ước chung của hai hay nhiều số là ước của tất cả các số đó. Ước chung lớn nhất của hai hay nhiều số là số lớn nhất trong tập hợp các ước chung của các số đó. Kí hiệu ƯC(a, b) là tập hợp các ước chung của a và b; ƯCLN(a, b) là ước chung lớn nhất của a và b. Chú ý: ta chỉ xét ước chung của các số khác 0. x ∈ ƯC(a, b, c) nếu a ⋮ x, b ⋮ x và c ⋮ x. Vd ƯC(18, 30) = {1; 2; 3; 6}, ƯCLN(18, 30) = 6.
- **Câu gợi nhắc:** HĐ1–3: "Viết Ư(24), Ư(28). Số nào có mặt ở cả hai tập? Số nào lớn nhất?"
- **Lưu ý (câu bẫy):** Bên lề: ƯC(a, b) là một **tập hợp**, ƯCLN(a, b) là một **số**. Viết "ƯCLN(18, 30) = {6}" hay "ƯC(18, 30) = 6" đều sai.
- **Suy luận:** "Số nào luôn là ước chung của mọi cặp số?" → 1. Bài mở đầu: cắt hai tấm gỗ 18 dm và 30 dm thành thanh dài bằng nhau, dài nhất có thể, không thừa → độ dài là ƯCLN(18, 30) = 6 dm.

### Điểm 2: Trường hợp đặc biệt: a ⋮ b thì ƯCLN(a, b) = b; ƯCLN với 1
- **Chuẩn sách (tr. 45, Nhận xét):** Trong các số đã cho, nếu số nhỏ nhất là ước của các số còn lại thì ƯCLN của các số đã cho chính là số nhỏ nhất ấy: nếu a ⋮ b thì ƯCLN(a, b) = b. Số 1 chỉ có một ước là 1, do đó ƯCLN(a, 1) = 1; ƯCLN(a, b, 1) = 1.
- **Câu gợi nhắc:** "Tìm ƯCLN(6, 18). Có cách nào nhanh hơn liệt kê ước không?" → 18 ⋮ 6 nên ƯCLN = 6.
- **Lưu ý (câu bẫy):** Câu ? "ƯCLN(90, 10) = ?" → 10 (90 ⋮ 10). Hay đi phân tích dài dòng, hoặc nhầm thành 90.
- **Suy luận:** "ƯCLN của một số với chính nó là gì?" → chính số đó. "ƯCLN của hai số có thể lớn hơn số nhỏ hơn không?" → Không.

### Điểm 3: Tìm ƯCLN bằng cách phân tích ra thừa số nguyên tố (3 bước)
- **Chuẩn sách (tr. 46):** Các bước tìm ƯCLN của hai hay nhiều số lớn hơn 1: (1) Phân tích mỗi số ra thừa số nguyên tố; (2) Chọn ra các thừa số nguyên tố chung; (3) Lập tích các thừa số đã chọn, mỗi thừa số lấy với số mũ nhỏ nhất. Tích đó là ƯCLN phải tìm. Vd 24 = 2³ · 3, 60 = 2² · 3 · 5 → ƯCLN(24, 60) = 2² · 3 = 12.
- **Câu gợi nhắc:** "Thừa số 5 có mặt trong 60 nhưng không có trong 24. Có chọn 5 không?" → Không, chỉ chọn thừa số **chung**.
- **Lưu ý (câu bẫy):** Lỗi hay gặp nhất: lấy số mũ **lớn nhất** (đó là cách tìm BCNN, Bài 12), hoặc chọn cả thừa số riêng. Kiểm tra: ƯCLN(45, 150), 45 = 3² · 5, 150 = 2 · 3 · 5² → 3 · 5 = 15.
- **Suy luận:** "Nếu hai số không có thừa số nguyên tố chung nào thì ƯCLN là gì?" → 1. Khi đó hai số gọi là **nguyên tố cùng nhau** (bên lề tr. 47); 2.35: hai hợp số vẫn có thể nguyên tố cùng nhau (vd 8 và 9).

### Điểm 4: Tìm ước chung thông qua ƯCLN
- **Chuẩn sách (tr. 46):** Để tìm ước chung của các số: (1) Tìm ƯCLN của các số đó; (2) Tìm các ước của ƯCLN đó. Vd ƯCLN(24, 28) = 4 → ƯC(24, 28) = Ư(4) = {1; 2; 4}.
- **Câu gợi nhắc:** "Biết ƯCLN(75, 105) = 15, tìm ƯC(75, 105)." → {1; 3; 5; 15}.
- **Lưu ý (câu bẫy):** Hay chỉ ghi ƯCLN mà quên liệt kê đủ các ước của nó (thiếu 1 hoặc thiếu chính nó).
- **Suy luận:** "Vì sao mọi ước chung đều là ước của ƯCLN?" (M4) → vì mỗi ước chung chỉ chứa các thừa số nguyên tố chung, với số mũ không vượt quá số mũ nhỏ nhất của thừa số đó trong các số đã cho, tức là chỉ dùng một phần các thừa số của ƯCLN.

### Điểm 5: Phân số tối giản; rút gọn bằng cách chia cho ƯCLN
- **Chuẩn sách (tr. 47):** Rút gọn phân số bằng cách chia cả tử và mẫu cho một ước chung khác 1 (nếu có). Phân số a/b gọi là phân số tối giản nếu a và b không có ước chung nào khác 1, nghĩa là ƯCLN(a, b) = 1. Để đưa một phân số chưa tối giản về phân số tối giản, ta chia cả tử và mẫu cho ƯCLN(a, b). Vd 18/30, ƯCLN(18, 30) = 6 → 18/30 = 3/5.
- **Câu gợi nhắc:** "16/10 đã tối giản chưa?" → chưa, ƯCLN = 2 → 8/5.
- **Lưu ý (câu bẫy):** Rút gọn 18/30 chia cho 3 được 6/10 rồi dừng → chưa tối giản. Chia ngay cho ƯCLN thì một lần là xong. Phải chia **cả tử và mẫu** cho cùng một số.
- **Suy luận:** "8/5 có tối giản không? Vì sao?" → có, ƯCLN(8, 5) = 1. "Phân số có tử và mẫu là hai số nguyên tố khác nhau luôn tối giản, đúng không?" → đúng.

**Tóm tắt một câu cả bài:** ƯC là tập các ước của tất cả các số, ƯCLN là số lớn nhất trong đó; tìm ƯCLN: phân tích ra thừa số nguyên tố, chọn thừa số chung, lấy số mũ nhỏ nhất; ƯC là các ước của ƯCLN; chia tử và mẫu cho ƯCLN được phân số tối giản.

> Em có biết (tr. 48): thuật toán Euclid tìm ƯCLN. Ngoài phần ghi nhớ chính.

## Tình huống mở đầu (trong sách)
- Bác thợ mộc cắt hai tấm gỗ 18 dm và 30 dm thành các thanh dài bằng nhau, không thừa mẩu nào. Độ dài lớn nhất của mỗi thanh? (Ví dụ 2: ƯCLN(18, 30) = **6 dm**.)
- Câu hỏi khởi động thầy dùng: "Có 12 cái bánh và 18 hộp sữa, chia đều cho các bạn, mỗi bạn cả bánh lẫn sữa, không thừa. Chia được nhiều nhất cho mấy bạn?"

## Kiến thức trọng tâm

### Phần 1: Ước chung và ước chung lớn nhất (tr. 44–45)
- **HĐ1:** Ư(24) = {1; 2; 3; 4; 6; 8; 12; 24}; Ư(28) = {1; 2; 4; 7; 14; 28}. **HĐ2:** ƯC(24, 28) = {1; 2; 4}. **HĐ3:** số lớn nhất là 4.
- **Định nghĩa** ƯC, ƯCLN; chỉ xét ước chung của các số khác 0. Ví dụ 1: ƯC(18, 30) = {1; 2; 3; 6}, ƯCLN = 6.
- **Trường hợp đặc biệt:** ƯCLN(6, 18) = 6 vì 18 ⋮ 6 (cách của Vuông ngắn hơn). a ⋮ b ⇒ ƯCLN(a, b) = b; ƯCLN(a, 1) = 1.
- **Câu ?:** ƯCLN(90, 10) = **10**.
- **Luyện tập 1:** 12 bóng xanh, 15 bóng đỏ chia đều cho 3 anh em: 3 ∈ ƯC(12, 15) nên **được**, mỗi người 4 bóng xanh và 5 bóng đỏ.
- **Vận dụng 1:** 40 nữ, 36 nam; số nhóm ∈ ƯC(40, 36) = {1; 2; 4}. a) **1, 2 hoặc 4 nhóm**. b) Nhiều nhất **4 nhóm** (mỗi nhóm 10 nữ, 9 nam).

### Phần 2: Cách tìm ƯCLN (tr. 45–47)
- Ba bước: phân tích; chọn thừa số chung; lấy số mũ nhỏ nhất. Vd ƯCLN(24, 60) = 2² · 3 = 12.
- **Câu ?:** ƯCLN(45, 150) = 3 · 5 = **15**.
- **Ví dụ 3:** ƯCLN(56, 140, 168) = 2² · 7 = 28.
- **Luyện tập 2:** 36 = 2² · 3², 84 = 2² · 3 · 7 → ƯCLN(36, 84) = **12**.
- **Vận dụng 2:** trung đội 24, 28, 36 chiến sĩ xếp hàng dọc đều nhau → nhiều nhất ƯCLN(24, 28, 36) = **4 hàng dọc**.
- **Tìm ƯC qua ƯCLN:** ƯC = Ư(ƯCLN). **Câu ?:** ƯC(75, 105) = Ư(15) = **{1; 3; 5; 15}**. Ví dụ 4: ƯC(75, 105, 120) = {1; 3; 5; 15}.
- **Thử thách nhỏ:** thu 56; 28; 42; 98 nghìn. a) Giá vé ∈ ƯC(56, 28, 42, 98) = Ư(14) = {1; 2; 7; 14}, lớn hơn 2 → **7 hoặc 14 nghìn đồng**. b) Tổng 224 nghìn; 224 : 7 = 32, 224 : 14 = 16; trong khoảng 20–40 → **32 học sinh** (vé 7 nghìn).

### Phần 3: Rút gọn về phân số tối giản (tr. 47–48)
- Rút gọn: chia tử và mẫu cho một ước chung khác 1. a/b tối giản ⇔ ƯCLN(a, b) = 1. Chia tử, mẫu cho ƯCLN để được phân số tối giản ngay. ƯCLN(a, b) = 1 thì a, b nguyên tố cùng nhau.
- **Câu ?:** 16/10 chưa tối giản; ƯCLN = 2 → **8/5**.
- **Ví dụ 5:** 8/5 tối giản; 36/54 = 2/3 (ƯCLN = 18).
- **Luyện tập 3:** a) 90/27, ƯCLN = 9 → **10/3**. b) 50/125, ƯCLN = 25 → **2/5**.

## Bài tập cuối bài (thầy giữ)
| Bài | Đề tóm tắt | Đáp án | Các bước chính | Gợi ý bậc 1 → 3 |
|---|---|---|---|---|
| 2.30a | ƯC(30, 45) | {1; 3; 5; 15} | ƯCLN = 15, lấy Ư(15) | 3: "Tìm ƯCLN trước rồi lấy ước của nó, hay liệt kê hai tập ước?" |
| 2.30b | ƯC(42, 70) | {1; 2; 7; 14} | ƯCLN = 14 | |
| 2.31a | ƯCLN(40, 70) | 10 | 40 = 2³ · 5; 70 = 2 · 5 · 7 → 2 · 5 | 2: "Thừa số nào có mặt ở cả hai?" |
| 2.31b | ƯCLN(55, 77) | 11 | 55 = 5 · 11; 77 = 7 · 11 | |
| 2.32a | ƯCLN(2² · 5; 2 · 3 · 5) | 2 · 5 = 10 | Chung: 2, 5; mũ nhỏ nhất | 2: "Số mũ của 2 ở hai số là mấy? Lấy cái nào?" |
| 2.32b | ƯCLN(2⁴ · 3; 2² · 3² · 5; 2⁴ · 11) | 2² = 4 | Chỉ 2 là chung cả ba số | 3: "3 có mặt trong số thứ ba không?" |
| 2.33 | a = 72, b = 96 | a) 72 = 2³ · 3², 96 = 2⁵ · 3; b) ƯCLN = 2³ · 3 = 24; ƯC = {1; 2; 3; 4; 6; 8; 12; 24} | | |
| 2.34a | 50/85 | Chưa tối giản; ƯCLN = 5 → 10/17 | | 2: "50 và 85 cùng chia hết cho số nào?" |
| 2.34b | 23/81 | Đã tối giản | 23 nguyên tố, 81 = 3⁴ → ƯCLN = 1 | |
| 2.35 | Hai ví dụ hai hợp số có ƯCLN = 1 | vd 8 và 9; 4 và 25; 14 và 15 | Hai số không có thừa số nguyên tố chung | 2: "Chọn số chỉ có thừa số 2 và số chỉ có thừa số 3 thử xem." |

## Bài tương tự để giải mẫu (bậc 4), đổi số so với sách
- Như 2.31: ƯCLN(48, 72): 48 = 2⁴ · 3, 72 = 2³ · 3² → 2³ · 3 = 24.
- Như 2.30: ƯC(20, 30) = Ư(10) = {1; 2; 5; 10}.
- Như Vận dụng 2: 18 nam, 24 nữ chia đội đều nhau → nhiều nhất ƯCLN(18, 24) = 6 đội, mỗi đội 3 nam 4 nữ.
- Như 2.34: 42/56, ƯCLN = 14 → 3/4.

## Lỗi sai thường gặp
- Lấy số mũ lớn nhất (nhầm sang BCNN), hoặc chọn cả thừa số không chung.
- Viết ƯCLN dưới dạng tập hợp, ƯC dưới dạng một số.
- Rút gọn chưa đến tối giản (chia cho ước chung nhưng không phải ƯCLN rồi dừng).
- Bài thực tế "nhiều nhất / lớn nhất" mà tìm ƯC rồi quên chọn số lớn nhất; hoặc dùng BCNN.
- Nghĩ hai hợp số thì không thể nguyên tố cùng nhau.

## Liên hệ thực tế
- Cắt gỗ, cắt vải thành đoạn bằng nhau dài nhất; chia đều quà (bánh, sữa, bóng) cho nhiều bạn nhất; xếp hàng diễu binh.

## Câu hỏi khảo bài / ôn tập theo mức độ (đáp án sau dấu →)
- **M1 Nhận biết**
  - Ước chung của hai số là gì? → số là ước của cả hai số.
  - ƯC(a, b) là tập hợp hay một số? ƯCLN(a, b)? → tập hợp; một số.
  - ƯCLN(7, 21) = ? → 7.
  - ƯCLN(15, 1) = ? → 1.
  - Phân số tối giản là phân số thế nào? → ƯCLN(tử, mẫu) = 1.
- **M2 Thông hiểu**
  - ƯCLN(18, 24) → 6.
  - ƯC(12, 18) → {1; 2; 3; 6}.
  - Rút gọn 24/36 về tối giản → 2/3.
  - ƯCLN(16, 40) → 8.
  - 9 và 16 có nguyên tố cùng nhau không? → Có.
- **M3 Vận dụng**
  - ƯCLN(60, 90, 135) → 15.
  - Có 24 bút, 32 vở chia đều thành các phần thưởng, nhiều nhất mấy phần? Mỗi phần mấy bút, mấy vở? → 8 phần; 3 bút, 4 vở.
  - Tìm x lớn nhất biết 48 ⋮ x và 60 ⋮ x → 12.
  - Tìm x biết 36 ⋮ x, 54 ⋮ x và x > 6 → x ∈ {9; 18}.
  - Rút gọn 126/180 → 7/10.
- **M4 Vận dụng cao**
  - Một mảnh đất 60 m × 84 m chia thành các ô vuông bằng nhau lớn nhất, không thừa. Cạnh ô dài bao nhiêu, có bao nhiêu ô? → 12 m; 35 ô.
  - Hai số tự nhiên liên tiếp có ƯCLN bằng bao nhiêu? Vì sao? → 1, vì ước chung của chúng phải là ước của hiệu, bằng 1.
  - Tìm hai số có ƯCLN là 6 và tích là 216 → 6 và 36, hoặc 12 và 18.
  - Chia 70 cho a dư 4, chia 90 cho a dư 2. Tìm a lớn nhất → a là ước chung của 66 và 88, a > 4 → a = 22 (hoặc 11).
  - Dùng thuật toán Euclid tìm ƯCLN(84, 36) (Em có biết) → 84 = 36 · 2 + 12; 36 = 12 · 3 → 12.
