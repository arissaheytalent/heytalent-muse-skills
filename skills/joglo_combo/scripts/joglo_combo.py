#!/usr/bin/env python3
"""Joglo combo: render prosedural scene joglo 8 step kumulatif + 7 trik combo.

Render-by-code murni PIL + ffmpeg, tanpa aset eksternal, tanpa kuota generate.
Satu scene kamera terkunci; tiap step menambah satu lapisan teknik di atas
geometri yang sama persis (bukti klaim "100% kode" yang jujur: geometri
tidak berubah antar tahap).

Pakai:
  python3 joglo_combo.py --out sampel.mp4            # sampel 360x640, 4 dtk
  python3 joglo_combo.py --out final.mp4 --w 720 --h 1280 --dur 12
  python3 joglo_combo.py --still tahap.png --step 8 --tricks 7
"""
import argparse, math, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter

STEPS = ["geometri", "shadow", "tekstur prosedural", "normal shading",
         "weathering", "instancing daun", "fog", "color grade + kolam"]
TRICKS = ["roughness PBR", "AO blob", "translucency", "bloom",
          "HDRI prosedural", "partikel pollen", "motion blur afterimage"]


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def scene(w, h, step, tricks, t=0.0):
    """Gambar satu frame. step 1..8, tricks 0..7, t detik (animasi pollen/air)."""
    rng = random.Random(42)  # deterministik: geometri sama di semua tahap
    img = Image.new("RGB", (w, h), (168, 196, 214) if step >= 4 else (190, 190, 190))
    d = ImageDraw.Draw(img, "RGBA")
    horizon = int(h * 0.62)
    # langit + gunung (step>=4 shading, step>=7 fog memudarkan)
    sky_top = (96, 150, 196) if step >= 4 else (150, 150, 150)
    sky_bot = (214, 232, 240) if step >= 4 else (200, 200, 200)
    for y in range(horizon):
        d.line([(0, y), (w, y)], fill=lerp(sky_top, sky_bot, y / horizon))
    fog = 0.45 if step >= 7 else 0.0
    mtn = lerp((88, 116, 96), (214, 232, 240), fog)
    d.polygon([(0, horizon), (int(w * .32), int(h * .30)), (int(w * .58), horizon)], fill=mtn)
    d.polygon([(int(w * .42), horizon), (int(w * .74), int(h * .36)), (w, horizon)],
              fill=lerp(mtn, (255, 255, 255), .18))
    # tanah rumput (tekstur prosedural step>=3)
    d.rectangle([0, horizon, w, h], fill=(96, 148, 74) if step >= 3 else (140, 140, 140))
    if step >= 3:
        for _ in range(900):
            x, y = rng.uniform(0, w), rng.uniform(horizon, h)
            g = rng.randint(-26, 26)
            d.line([(x, y), (x + rng.uniform(-3, 3), y - rng.uniform(3, 9))],
                   fill=(96 + g, 148 + g, 74 + g))
    # kolam + pantulan (step 8); trik HDRI menambah kilau langit di air
    if step >= 8:
        pond = [int(w * .08), int(h * .80), int(w * .92), int(h * .95)]
        d.ellipse(pond, fill=(120, 176, 204) if tricks >= 5 else (104, 156, 188))
        for i in range(26):
            yy = pond[1] + (pond[3] - pond[1]) * (i / 26)
            off = math.sin(t * 2 + i) * w * .012
            d.line([(w * .30 + off, yy), (w * .70 + off, yy)],
                   fill=(226, 240, 248, 130), width=max(1, h // 640))
    # joglo: geometri tetap sejak step 1
    cx, base = w // 2, int(h * .78)
    bw, bh = int(w * .56), int(h * .20)          # badan
    roof_y = base - bh
    wood = (122, 82, 48) if step >= 3 else (128, 128, 128)
    wood_d = lerp(wood, (0, 0, 0), .35)
    if step >= 2:  # shadow
        d.ellipse([cx - bw * .72, base - h * .015, cx + bw * .72, base + h * .035],
                  fill=(40, 60, 34, 110))
    if tricks >= 2:  # AO blob di kaki bangunan
        d.ellipse([cx - bw * .55, base - h * .03, cx + bw * .55, base + h * .02],
                  fill=(20, 26, 18, 120))
    # tiang + dinding
    d.rectangle([cx - bw // 2, roof_y, cx + bw // 2, base], fill=wood)
    if step >= 3:  # papan prosedural
        for x in range(cx - bw // 2, cx + bw // 2, max(6, w // 60)):
            d.line([(x, roof_y), (x, base)], fill=wood_d, width=1)
    if step >= 5:  # weathering: bercak gelap deterministik
        for _ in range(160):
            x, y = rng.uniform(cx - bw / 2, cx + bw / 2), rng.uniform(roof_y, base)
            r = rng.uniform(2, w * .012)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(60, 44, 30, 70))
    # pintu + jendela menyala (translucency trik 3 = cahaya tembus)
    glow = (255, 196, 96) if tricks >= 3 else (70, 52, 36)
    d.rectangle([cx - bw * .09, base - bh * .62, cx + bw * .09, base], fill=glow)
    for sx in (-1, 1):
        d.rectangle([cx + sx * bw * .34 - bw * .08, base - bh * .66,
                     cx + sx * bw * .34 + bw * .08, base - bh * .30], fill=glow)
    # atap joglo bertingkat (normal shading step>=4: sisi terang/gelap)
    tile = (150, 84, 52) if step >= 3 else (110, 110, 110)
    for i, (rw, ry, rh) in enumerate([(1.30, 0, .085), (.92, .085, .075), (.55, .16, .07)]):
        y1 = roof_y - int(h * ry); y0 = y1 - int(h * rh)
        half = bw * rw / 2
        d.polygon([(cx - half, y1), (cx, y0), (cx + half, y1)], fill=tile)
        if step >= 4:
            d.polygon([(cx, y0), (cx + half, y1), (cx, y1)],
                      fill=lerp(tile, (0, 0, 0), .28))
        if step >= 3:  # garis genteng
            for k in range(1, 5):
                yy = y0 + (y1 - y0) * k / 5
                ww = half * k / 5
                d.line([(cx - ww, yy), (cx + ww, yy)], fill=lerp(tile, (0, 0, 0), .3), width=1)
    d.rectangle([cx - w * .012, roof_y - int(h * .245), cx + w * .012,
                 roof_y - int(h * .225)], fill=wood_d)  # mustaka
    # pohon instancing daun (step>=6): kartu daun deterministik
    leaves = 0
    if step >= 6:
        for tx, ts in [(w * .13, 1.0), (w * .87, .85), (w * .24, .6)]:
            ty = int(h * .80)
            d.rectangle([tx - w * .012, ty - h * .16 * ts, tx + w * .012, ty], fill=wood_d)
            for _ in range(int(420 * ts)):
                a, r = rng.uniform(0, 6.283), rng.uniform(0, w * .11 * ts)
                x, y = tx + math.cos(a) * r, ty - h * .20 * ts + math.sin(a) * r * .8
                g = rng.randint(-30, 40)
                d.ellipse([x - 3, y - 2, x + 3, y + 2], fill=(52 + g, 128 + g, 58 + g))
                leaves += 1
    img = img.convert("RGB")
    if step >= 8:  # color grade hangat
        warm = Image.new("RGB", (w, h), (255, 214, 160))
        img = Image.blend(img, warm, 0.10)
    if tricks >= 1:  # roughness: kilau lembut di atap
        ov = Image.new("RGBA", (w, h), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        od.polygon([(cx - bw * .5, roof_y), (cx, roof_y - int(h * .17)),
                    (cx - bw * .1, roof_y)], fill=(255, 240, 210, 46))
        img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
    if tricks >= 4:  # bloom: glow jendela/pintu
        glow_img = img.filter(ImageFilter.GaussianBlur(max(2, w // 90)))
        img = Image.blend(img, glow_img, 0.35)
    if tricks >= 6:  # pollen melayang
        d = ImageDraw.Draw(img, "RGBA")
        prng = random.Random(7)
        for _ in range(90):
            x = (prng.uniform(0, w) + t * w * .03) % w
            y = prng.uniform(h * .25, h * .85) + math.sin(t * 1.7 + x) * 6
            d.ellipse([x, y, x + 3, y + 3], fill=(255, 240, 190, 170))
    return img, leaves


def label(img, text):
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([14, 14, 14 + 9 * len(text), 52], 10, fill=(20, 24, 20, 165))
    d.text((26, 24), text, fill=(255, 246, 230))
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="joglo-combo-sampel.mp4")
    ap.add_argument("--still")
    ap.add_argument("--w", type=int, default=360)
    ap.add_argument("--h", type=int, default=640)
    ap.add_argument("--dur", type=float, default=4.0)
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--step", type=int, default=8)
    ap.add_argument("--tricks", type=int, default=7)
    a = ap.parse_args()
    if a.still:
        img, leaves = scene(a.w, a.h, a.step, a.tricks)
        label(img, f"step {a.step}/8 + {a.tricks} trik").save(a.still)
        print(f"still {a.still} step={a.step} tricks={a.tricks} kartu_daun={leaves}")
        return
    n = int(a.dur * a.fps)
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{a.w}x{a.h}", "-r", str(a.fps), "-i", "-", "-an",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", a.out],
        stdin=subprocess.PIPE)
    prev = None
    for i in range(n):
        t = i / a.fps
        # tangga kumulatif: 8 step lalu 7 trik menyala satu-satu
        phase = t / a.dur
        if phase < 0.62:
            step = min(8, 1 + int(phase / 0.62 * 8)); tricks = 0
            txt = f"STEP {step}/8 {STEPS[step-1]}"
        else:
            step = 8; tricks = min(7, 1 + int((phase - 0.62) / 0.38 * 7))
            txt = f"+TRIK {tricks}/7 {TRICKS[tricks-1]}"
        img, _ = scene(a.w, a.h, step, tricks, t)
        if tricks >= 7 and prev is not None:  # afterimage
            img = Image.blend(prev, img, 0.72)
        prev = img
        label(img, txt)
        proc.stdin.write(img.tobytes())
    proc.stdin.close(); proc.wait()
    if proc.returncode:
        sys.exit("ffmpeg gagal")
    print(f"render {a.out} {a.w}x{a.h} {a.dur}s {n} frame: 8 step + 7 trik kumulatif")


if __name__ == "__main__":
    main()
