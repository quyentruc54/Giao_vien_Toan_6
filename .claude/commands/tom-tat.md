---
description: Tóm tắt bài học thành 1 ảnh sơ đồ tư duy khổ A4 (lí thuyết + ví dụ ngắn)
argument-hint: "[số bài, có thể bỏ trống]"
---
Tạo sơ đồ tư duy tóm tắt một bài học, gói gọn trong 1 trang A4 (ảnh PNG 300 dpi + PDF để in).

1. Bài cần tóm tắt: $ARGUMENTS (nếu trống, lấy bài đang học trong `hoc-sinh/tien-do.md`; nếu vẫn chưa rõ thì hỏi em).
2. Đọc file kiến thức của bài trong `kien-thuc/`, nhất là mục "Các điểm cần ghi nhớ". Nếu chưa có file, xem trang sách gốc bằng `python -I cong-cu/xem-trang.py <trang>` (trang lấy từ `kien-thuc/00-muc-luc.md`). **Không bịa nội dung.**
3. Viết file `tom-tat/bai-XX.json` (XX là số bài, 2 chữ số) theo cấu trúc ghi ở đầu file `cong-cu/so-do-tu-duy.py`. Quy tắc nội dung:
   - `trung_tam`: tên bài. `phu_de`: môn, bộ sách, chương, trang SGK.
   - **4–7 nhánh**, đi theo các điểm cần ghi nhớ. Nên có thêm một nhánh "Hệ quả hay dùng" cho những điều suy luận ra được.
   - Mỗi nhánh có: `y` là lí thuyết ngắn gọn, đúng như sách (định nghĩa, quy tắc, công thức); `vi_du` là 1–2 ví dụ ngắn; `luu_y` là lỗi hay gặp, nếu có.
   - Ví dụ lấy từ phần Ví dụ hoặc HĐ trong sách, hoặc thầy tự ra. **Không dùng đề hay đáp án của Luyện tập, Bài tập trong sách**, vì đó là bài em phải tự làm.
   - Dùng `**...**` để in đậm từ khoá. Viết ký hiệu chuẩn: dấu trừ − (không dùng gạch nối -), ×, ·, ∈, ℤ, ℕ, ≤, ≥, ², ³.
   - `ghi_nho`: 1–2 câu chốt cả bài.
4. Chạy `python -I cong-cu/so-do-tu-duy.py tom-tat/bai-XX.json`. Nếu báo nội dung quá dài, hoặc cỡ chữ dưới 8 pt: rút gọn các ý rồi chạy lại.
5. **Mở ảnh PNG ra xem lại**: có sai nội dung, lỗi chữ, ngắt dòng xấu hay hộp nào lệch không. Sửa JSON rồi chạy lại cho đến khi đẹp.
6. Báo em đường dẫn file PNG và PDF (in được trên giấy A4). Gợi ý em dùng sơ đồ mà **không học vẹt**: lấy giấy che một nhánh, tự nói lại nội dung nhánh đó rồi mở ra kiểm tra. Nếu em chưa làm Giai đoạn 1 (Ghi nhớ) của bài, khuyên em tự nhắc lại các điểm trước rồi mới xem sơ đồ.
