"""Vẽ sơ đồ tư duy của một bài học trên đúng 1 trang A4 (PNG 300 dpi + PDF).

Cách dùng:  python -I cong-cu/so-do-tu-duy.py tom-tat/bai-15.json
Kết quả:    tom-tat/bai-15.png và tom-tat/bai-15.pdf (cạnh file JSON)

Cấu trúc JSON:
{
  "tieu_de":   "Bài 15. QUY TẮC DẤU NGOẶC",
  "phu_de":    "Toán 6 – Kết nối tri thức · Chương III · SGK trang 67–68",
  "trung_tam": "QUY TẮC DẤU NGOẶC",
  "nhanh": [                                  # 3–7 nhánh
    {"ten": "Tên nhánh",
     "y":     ["ý lí thuyết, có thể **in đậm**", "..."],
     "vi_du": ["ví dụ ngắn", "..."],          # không bắt buộc
     "luu_y": ["lỗi hay gặp", "..."]}         # không bắt buộc
  ],
  "ghi_nho": "Một câu ghi nhớ cả bài, có thể **in đậm**"
}
Nếu nội dung quá dài không vừa 1 trang, script báo lỗi (mã 2): hãy rút gọn rồi chạy lại.
"""
import json
import re
import sys
from pathlib import Path

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

S = 2                      # vẽ gấp đôi rồi thu nhỏ để nét mịn
W, H = 2480 * S, 3508 * S  # A4 ở 300 dpi
M = 100 * S                # lề

FONT_DIR = Path("C:/Windows/Fonts")
FONT_FILES = {
    False: ["segoeui.ttf", "seguisym.ttf", "cambria.ttc"],
    True: ["segoeuib.ttf", "seguisym.ttf", "cambriab.ttf"],
}
PALETTE = ["#1E88E5", "#43A047", "#FB8C00", "#8E24AA", "#E53935",
           "#00897B", "#3949AB", "#6D4C41"]
DARK = "#263238"
RED = "#C62828"

_cmaps, _fonts = {}, {}


def cmap(name):
    if name not in _cmaps:
        t = TTFont(FONT_DIR / name, fontNumber=0)
        _cmaps[name] = set(t.getBestCmap())
    return _cmaps[name]


def fonts(size, bold):
    key = (size, bold)
    if key not in _fonts:
        _fonts[key] = [(ImageFont.truetype(str(FONT_DIR / n), size), cmap(n))
                       for n in FONT_FILES[bold]]
    return _fonts[key]


def runs(text, size, bold):
    """Chia chuỗi thành các đoạn, mỗi đoạn dùng font có đủ chữ."""
    fl = fonts(size, bold)
    out = []
    for ch in text:
        f = next((f for f, cm in fl if ord(ch) in cm or ch == " "), fl[0][0])
        if out and out[-1][1] is f:
            out[-1][0] += ch
        else:
            out.append([ch, f])
    return out


def tlen(text, size, bold):
    return sum(f.getlength(s) for s, f in runs(text, size, bold))


def put(draw, x, y, text, size, bold, fill):
    """Vẽ chữ; y là mép trên của dòng."""
    base = y + size * 1.0
    for s, f in runs(text, size, bold):
        draw.text((x, base), s, font=f, fill=fill, anchor="ls")
        x += f.getlength(s)


def tokens(text, bold_all=False):
    """'a **b c** d' -> [(từ, đậm, số_dấu_cách_trước)]. Giữ nguyên nhiều dấu cách liền nhau."""
    out, space = [], 0
    for i, part in enumerate(text.split("**")):
        bold = bold_all or i % 2 == 1
        for j, w in enumerate(part.split(" ")):
            if j > 0:
                space += 1
            if w:
                out.append((w, bold, space if out else 0))
                space = 0
    return out


OPS = {"=", "+", "−", "-", "×", ":", "·", "→", "≠", "≤", "≥", "<", ">"}
MATH = re.compile(r"[\d+−\-=()\[\]×:·≠≤≥<>.,;a-z]{1,10}")


def wrap(toks, width, size, first_indent=0, indent=0):
    """Ngắt dòng. Trả về list dòng, mỗi dòng là list (x, từ, đậm).
    Trong công thức: ưu tiên ngắt trước dấu "=" cuối cùng, không để dấu phép tính ở cuối dòng."""
    sp = tlen(" ", size, False)
    toks = [(w, b, n, tlen(w, size, b)) for w, b, n in toks]

    def end(seq, start):
        x = start
        for k, (w, b, n, wl) in enumerate(seq):
            x += (sp * n if k else 0) + wl
        return x

    lines, cur = [], []
    for t in toks:
        start = indent if lines else first_indent
        if cur and end(cur + [t], start) > width:
            k = len(cur)
            eqs = [i for i, c in enumerate(cur) if c[0] == "=" and i > 0]
            if t[2] == 0 and len(cur) > 1:          # dấu câu dính chữ trước: kéo cả chữ đó xuống
                k = len(cur) - 1
            elif MATH.fullmatch(t[0]) and eqs and end(cur[eqs[-1]:] + [t], indent) <= width:
                k = eqs[-1]
            elif cur[-1][0] in OPS and len(cur) > 1 and cur[-1][2] > 0:   # dấu dính chữ trước thì không tách
                k = len(cur) - 1
            lines.append(cur[:k])
            cur = cur[k:]
        cur.append(t)
    if cur:
        lines.append(cur)

    out = []
    for li, line in enumerate(lines):
        x = first_indent if li == 0 else indent
        row = []
        for k, (w, b, n, wl) in enumerate(line):
            x += sp * n if k else 0
            row.append((x, w, b))
            x += wl
        out.append(row)
    return out


def blend(hex_color, other, t):
    a = [int(hex_color[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(other[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(a, b))


# ---------- một nhánh (hộp) ----------

def branch_box(br, idx, color, width, size, draw=None, x0=0, y0=0):
    """Đo (draw=None) hoặc vẽ một hộp nhánh. Trả về chiều cao."""
    lh = size * 1.30
    pad = size * 0.65
    tsize = round(size * 1.12)
    dark = blend(color, "#000000", 0.35)
    tint = blend(color, "#FFFFFF", 0.90)
    inner = width - 2 * pad

    title = wrap(tokens(f"{idx}. {br['ten']}", True), inner, tsize)
    head_h = len(title) * tsize * 1.25 + pad * 1.1

    blocks = []  # (kiểu, dòng)
    bullet_w = tlen("•  ", size, True)
    for t in br.get("y", []):
        blocks.append(("y", wrap(tokens(t), inner, size, bullet_w, bullet_w)))
    vd_w = tlen("Vd:  ", size, True)
    for t in br.get("vi_du", []):
        blocks.append(("vd", wrap(tokens(t), inner - pad * 0.8, size, vd_w, vd_w)))
    luu = br.get("luu_y", [])
    if isinstance(luu, str):
        luu = [luu]
    lu_w = tlen("Lưu ý:  ", size, True)
    for t in luu:
        blocks.append(("lu", wrap(tokens(t), inner, size, lu_w, 0)))

    body_h = pad * 0.8
    for kind, lines in blocks:
        body_h += len(lines) * lh + (size * 0.45 if kind == "vd" else size * 0.25)
    body_h += pad * 0.5
    total = head_h + body_h

    if draw is None:
        return total

    r = size * 0.7
    draw.rounded_rectangle([x0, y0, x0 + width, y0 + total], r, fill=tint,
                           outline=color, width=round(size * 0.14))
    draw.rounded_rectangle([x0, y0, x0 + width, y0 + head_h], r, fill=color)
    draw.rectangle([x0, y0 + head_h - r, x0 + width, y0 + head_h], fill=color)
    y = y0 + pad * 0.55
    for line in title:
        for x, w, b in line:
            put(draw, x0 + pad + x, y, w, tsize, True, "#FFFFFF")
        y += tsize * 1.25

    y = y0 + head_h + pad * 0.8
    for kind, lines in blocks:
        if kind == "vd":
            hh = len(lines) * lh + size * 0.2
            draw.rounded_rectangle([x0 + pad * 0.6, y - size * 0.12,
                                    x0 + width - pad * 0.6, y + hh - size * 0.12],
                                   size * 0.35, fill="#FFFFFF",
                                   outline=blend(color, "#FFFFFF", 0.55),
                                   width=max(1, round(size * 0.05)))
            put(draw, x0 + pad, y, "Vd:", size, True, dark)
            xo = pad * 0.4
        elif kind == "y":
            put(draw, x0 + pad, y, "•", size, True, color)
            xo = 0
        else:
            put(draw, x0 + pad, y, "Lưu ý:", size, True, RED)
            xo = 0
        for line in lines:
            for x, w, b in line:
                put(draw, x0 + pad + xo + x, y, w, size, b,
                    RED if (kind == "lu" and b) else DARK)
            y += lh
        y += size * 0.45 if kind == "vd" else size * 0.25
    return total


# ---------- cả trang ----------

def split_columns(heights, gap):
    n = len(heights)
    if n == 1:
        return 1
    best, bk = None, 1
    for k in range(1, n):
        a = sum(heights[:k]) + gap * (k - 1)
        b = sum(heights[k:]) + gap * (n - k - 1)
        if best is None or max(a, b) < best:
            best, bk = max(a, b), k
    return bk


def render(data, out_png):
    nh = data["nhanh"]
    center_w = 400 * S
    gap_x = 55 * S
    col_w = (W - 2 * M - center_w - 2 * gap_x) // 2

    head_top = M
    title_size, sub_size = 86 * S, 42 * S
    head_h = title_size * 1.25 + sub_size * 1.4 + 40 * S

    for size in range(58 * S, 23 * S, -S):   # chọn cỡ chữ lớn nhất còn vừa trang
        gsize = round(size * 1.08)
        note = wrap(tokens("**GHI NHỚ NHANH:**  " + data.get("ghi_nho", "")),
                    W - 2 * M - 2 * 40 * S, gsize)
        foot_h = len(note) * gsize * 1.32 + 2 * 34 * S if data.get("ghi_nho") else 0
        mid_top = head_top + head_h + 30 * S
        mid_bot = H - M - foot_h - (40 * S if foot_h else 0)
        avail = mid_bot - mid_top
        hs = [branch_box(b, i + 1, PALETTE[i % len(PALETTE)], col_w, size)
              for i, b in enumerate(nh)]
        gap_min = size * 0.9
        k = split_columns(hs, gap_min)
        cols = [list(range(k)), list(range(k, len(nh)))]
        need = max(sum(hs[i] for i in c) + gap_min * max(0, len(c) - 1) for c in cols)
        if need <= avail:
            break
    else:
        sys.exit(2)

    img = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(img)

    # Tiêu đề
    tw = tlen(data["tieu_de"], title_size, True)
    put(d, (W - tw) / 2, head_top, data["tieu_de"], title_size, True, DARK)
    if data.get("phu_de"):
        sw = tlen(data["phu_de"], sub_size, False)
        put(d, (W - sw) / 2, head_top + title_size * 1.3, data["phu_de"], sub_size, False, "#607D8B")
    yl = head_top + head_h - 12 * S
    d.line([(M, yl), (W - M, yl)], fill="#CFD8DC", width=4 * S)

    # Nút trung tâm
    cx, cy = W / 2, (mid_top + mid_bot) / 2
    csize = round(size * 1.45)
    ctext = wrap(tokens(data["trung_tam"], True), center_w - 60 * S, csize)
    ch = len(ctext) * csize * 1.25 + 70 * S

    # Vị trí các hộp
    boxes = []  # (i, x, y, h, bên)
    for side, c in enumerate(cols):
        if not c:
            continue
        tot = sum(hs[i] for i in c)
        free = avail - tot
        g = min(free / max(1, len(c) - 1), size * 3) if len(c) > 1 else 0
        y = mid_top + (free - g * (len(c) - 1)) / 2
        x = M if side == 0 else W - M - col_w
        for i in c:
            boxes.append((i, x, y, hs[i], side))
            y += hs[i] + g

    # Đường nối (vẽ trước để nút trung tâm đè lên)
    for i, x, y, h, side in boxes:
        color = PALETTE[i % len(PALETTE)]
        tx = x + col_w if side == 0 else x
        ty = y + min(h / 2, size * 2.2)
        sx = cx
        mx = (sx + tx) / 2
        pts = []
        for s in range(61):
            t = s / 60
            u = 1 - t
            px = u**3 * sx + 3 * u * u * t * mx + 3 * u * t * t * mx + t**3 * tx
            py = u**3 * cy + 3 * u * u * t * cy + 3 * u * t * t * ty + t**3 * ty
            pts.append((px, py))
        d.line(pts, fill=color, width=round(size * 0.28), joint="curve")
        d.ellipse([tx - size * 0.3, ty - size * 0.3, tx + size * 0.3, ty + size * 0.3], fill=color)

    d.rounded_rectangle([cx - center_w / 2, cy - ch / 2, cx + center_w / 2, cy + ch / 2],
                        ch / 2.2, fill=DARK, outline="#FFFFFF", width=6 * S)
    y = cy - ch / 2 + 35 * S
    for line in ctext:
        lw = line[-1][0] + tlen(line[-1][1], csize, True)
        for x, w, b in line:
            put(d, cx - lw / 2 + x, y, w, csize, True, "#FFFFFF")
        y += csize * 1.25

    for i, x, y, h, side in boxes:
        branch_box(nh[i], i + 1, PALETTE[i % len(PALETTE)], col_w, size, d, x, y)

    # Ghi nhớ nhanh
    if foot_h:
        fy = H - M - foot_h
        d.rounded_rectangle([M, fy, W - M, H - M], 30 * S, fill="#FFF8E1",
                            outline="#FFB300", width=5 * S)
        y = fy + 34 * S
        for line in note:
            for x, w, b in line:
                put(d, M + 40 * S + x, y, w, gsize, b, "#E65100" if b else DARK)
            y += gsize * 1.32

    img = img.resize((W // S, H // S), Image.LANCZOS)
    img.save(out_png, dpi=(300, 300))
    img.save(out_png.with_suffix(".pdf"), resolution=300)
    return size / S


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src = Path(sys.argv[1])
    data = json.loads(src.read_text(encoding="utf-8"))
    out = src.with_suffix(".png")
    try:
        size = render(data, out)
    except SystemExit as e:
        if e.code == 2:
            print("LỖI: nội dung quá dài, không vừa 1 trang A4. Hãy rút gọn các ý rồi chạy lại.")
        raise
    print(out)
    print(out.with_suffix(".pdf"))
    print(f"Cỡ chữ nội dung: {size:.0f}px ở 300 dpi (≈ {size * 72 / 300:.1f} pt). "
          + ("Chữ hơi nhỏ, nên rút gọn bớt." if size * 72 / 300 < 8 else "Đọc tốt khi in."))


if __name__ == "__main__":
    main()
