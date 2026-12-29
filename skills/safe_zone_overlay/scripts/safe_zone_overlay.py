#!/usr/bin/env python3
"""Overlay grid zona aman 9:16 (1080x1920 acuan, skala otomatis)."""
import argparse
from PIL import Image, ImageDraw

ZONES = [  # nama, (x0,y0,x1,y1) @1080x1920, warna RGBA
    ("inti gabungan", (120, 288, 888, 1248), (0, 220, 120, 255)),
    ("band praktis", (60, 180, 920, 1560), (255, 210, 0, 255)),
    ("tombol kanan", (920, 840, 1080, 1560), (255, 60, 60, 255)),
    ("header bahaya", (0, 0, 1080, 180), (255, 60, 60, 160)),
    ("caption bahaya", (0, 1560, 1080, 1920), (255, 60, 60, 160)),
    ("eyeline y1020", (60, 950, 920, 1100), (80, 180, 255, 255)),
]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--size", default="1080x1920")
    ap.add_argument("--frame")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    w, h = map(int, a.size.lower().split("x"))
    sx, sy = w / 1080, h / 1920
    base = Image.open(a.frame).convert("RGBA").resize((w, h)) if a.frame \
        else Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(base)
    for name, (x0, y0, x1, y1), col in ZONES:
        box = [x0 * sx, y0 * sy, x1 * sx, y1 * sy]
        d.rectangle(box, outline=col, width=max(2, w // 360))
        d.text((box[0] + 6, box[1] + 4), name, fill=col)
    (base.convert("RGB") if a.out.lower().endswith((".jpg", ".jpeg")) else base).save(a.out)
    print(f"OK {a.out} {w}x{h} zona={len(ZONES)}")

if __name__ == "__main__":
    main()
