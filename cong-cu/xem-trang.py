"""Xuất ảnh các trang sách Toán 6 (bản scan) để thầy đọc.

Cách dùng:  python -I cong-cu/xem-trang.py 29 30 31
            python -I cong-cu/xem-trang.py 29-33
Số nhập vào là SỐ TRANG IN TRÊN SÁCH (trang PDF = trang sách + 1).
Ảnh được lưu vào thư mục tạm của hệ thống, đường dẫn in ra màn hình.
Tuỳ chọn: --tap 2 để đọc tập 2 (file sach-goc/toan 6-2.pdf), --dpi 110.
"""
import argparse
import os
import sys
import tempfile
from pathlib import Path

import pymupdf

GOC = Path(__file__).resolve().parent.parent / "sach-goc"
LECH_TRANG = 1  # trang PDF = trang sách + 1


def doc_so_trang(ds):
    trang = []
    for muc in ds:
        if "-" in muc:
            a, b = muc.split("-", 1)
            trang.extend(range(int(a), int(b) + 1))
        else:
            trang.append(int(muc))
    return trang


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("trang", nargs="+")
    ap.add_argument("--tap", default="1")
    ap.add_argument("--dpi", type=int, default=110)
    a = ap.parse_args()

    pdf = GOC / f"toan 6-{a.tap}.pdf"
    if not pdf.exists():
        sys.exit(f"Không thấy file {pdf}")
    doc = pymupdf.open(pdf)
    thu_muc = Path(tempfile.gettempdir()) / "toan6-trang"
    thu_muc.mkdir(exist_ok=True)

    for t in doc_so_trang(a.trang):
        idx = t + LECH_TRANG - 1
        if not 0 <= idx < doc.page_count:
            print(f"Bỏ qua trang {t}: ngoài phạm vi")
            continue
        ra = thu_muc / f"tap{a.tap}-trang{t:03d}.png"
        doc[idx].get_pixmap(dpi=a.dpi).save(ra)
        print(ra)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
