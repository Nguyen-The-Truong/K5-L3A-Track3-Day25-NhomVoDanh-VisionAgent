"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    xmin, ymin, xmax, ymax = (float(v) for v in box)
    sx, sy = img_w / 1000.0, img_h / 1000.0
    px = [round(xmin * sx), round(ymin * sy), round(xmax * sx), round(ymax * sy)]
    # Kẹp vào khung ảnh để không vẽ ra ngoài.
    return [min(max(px[0], 0), img_w), min(max(px[1], 0), img_h),
            min(max(px[2], 0), img_w), min(max(px[3], 0), img_h)]


def _load_font(size: int):
    for name in ("DejaVuSans.ttf", "Arial.ttf", "/System/Library/Fonts/Supplemental/Arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    try:
        return ImageFont.load_default(size=size)
    except TypeError:  # Pillow < 10.1
        return ImageFont.load_default()


def _draw_label(draw: ImageDraw.ImageDraw, xy, text: str, color, font, img_w: int,
                avoid=None) -> None:
    """Nhãn chữ trắng trên nền màu của box, đặt ngay trên cạnh trên; nếu không đủ chỗ
    (sát mép hoặc đè lên caption `avoid` = [x0, y0, x1, y1]) thì đặt vào trong box."""
    x, y = xy
    l, t, r, b = draw.textbbox((0, 0), text, font=font)
    lw, lh = (r - l) + 2 * max(2, (b - t) // 4), (b - t) + 2 * max(2, (b - t) // 4)
    pad = max(2, (b - t) // 4)
    bx0 = min(max(x, 0), max(img_w - lw, 0))

    def hits(by0):
        return avoid is not None and bx0 < avoid[2] and bx0 + lw > avoid[0] and by0 < avoid[3] and by0 + lh > avoid[1]

    by0 = y - lh
    if by0 < 0 or hits(by0):
        by0 = max(y, 0)
        if hits(by0):
            by0 = avoid[3]
    draw.rectangle([bx0, by0, bx0 + lw, by0 + lh], fill=color)
    draw.text((bx0 + pad - l, by0 + pad - t), text, fill=(255, 255, 255), font=font)


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with Image.open(image_path) as src:
        im = ImageOps.exif_transpose(src).convert("RGB")
    w, h = im.size
    draw = ImageDraw.Draw(im)
    width = max(3, round(min(w, h) / 200))
    font = _load_font(max(12, round(min(w, h) / 40)))

    boxes = [(box, color, label) for box, color, label in
             ((gold_box, GOLD_COLOR, "GOLD"), (pred_box, PRED_COLOR, "PRED")) if box is not None]
    for box, color, _ in boxes:
        draw.rectangle(norm1000_to_pixels(box, w, h), outline=color, width=width)

    # Caption vẽ sau box (nền đen) nhưng trước nhãn, để nhãn né được vùng caption.
    cap_rect = None
    if caption:
        l, t, r, b = draw.textbbox((0, 0), caption, font=font)
        pad = max(3, (b - t) // 3)
        cap_rect = [0, 0, r - l + 2 * pad, b - t + 2 * pad]
        draw.rectangle(cap_rect, fill=(0, 0, 0))
        draw.text((pad - l, pad - t), caption, fill=(255, 255, 255), font=font)

    for box, color, label in boxes:
        x0, y0, _, _ = norm1000_to_pixels(box, w, h)
        _draw_label(draw, (x0, y0), label, color, font, w, avoid=cap_rect)

    im.save(out_path, format="PNG")
    return out_path
