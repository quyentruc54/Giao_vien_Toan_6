# Hướng dẫn cho phụ huynh

## Chuẩn bị (làm một lần)
1. Sách Toán 6 tập 1 đã nằm ở `sach-goc/toan 6-1.pdf`. Khi có tập 2, chép vào cùng thư mục với tên `toan 6-2.pdf`.
2. File PDF là **bản scan** (ảnh chụp trang), Claude phải xem ảnh từng trang. Công cụ `cong-cu/xem-trang.py` làm việc này (cần Python và thư viện PyMuPDF, máy đã có sẵn).
3. Mở Claude Code tại thư mục này và nói: **"Đọc sách trong sach-goc và soạn kiến thức cho bài 1"** (sau đó bài 2, 3…). Claude sẽ tạo file `kien-thuc/bai-0X-....md` theo mẫu `kien-thuc/_mau-bai-hoc.md`, kèm đáp án bài tập để thầy kiểm tra bài con.
4. Nên xem lại mỗi file kiến thức một lượt, nhất là đáp án bài tập, để chắc chắn đúng với sách.

## Khi con học
Mở Claude Code tại thư mục này. Con có thể gõ:
- `/hoc-bai 6` hoặc `/hoc-bai`: ôn luyện bài con **đã học trên lớp** (hoặc làm tiếp bài đang dở), theo 3 giai đoạn **Ghi nhớ → Luyện tập → Nâng cao**
- `/khao-bai`: thầy kiểm tra bài cũ
- `/tom-tat 15`: tạo sơ đồ tư duy tóm tắt bài, gói trong 1 trang A4 (ảnh PNG + PDF trong thư mục `tom-tat/`, in được)
- `/on-tap chương II`: ôn trước khi kiểm tra
- `/giai-bai bài 2.15 trang 37`: con đang vướng một bài, thầy hướng dẫn từng bước (không giải hộ)
- Hoặc cứ hỏi tự nhiên: "Thầy ơi, số nguyên tố là gì ạ?"

Xem ví dụ đầy đủ từ học bài mới đến ôn thi: [HUONG-DAN-VI-DU-BAI-15.md](HUONG-DAN-VI-DU-BAI-15.md).

Thầy sẽ không đưa đáp số bài tập về nhà. Con cần ghi các bước làm ra giấy và gõ lại cho thầy xem.

Cuối buổi, con chào "Em nghỉ đây ạ" để thầy ghi lại tiến độ vào `hoc-sinh/tien-do.md`. Phụ huynh mở file này để xem con học đến đâu, còn yếu chỗ nào, hay sai kiểu gì.

## Tùy chỉnh
- Muốn đổi cách xưng hô (cô/thầy, con/em) hay cách dạy: sửa file `CLAUDE.md`.
