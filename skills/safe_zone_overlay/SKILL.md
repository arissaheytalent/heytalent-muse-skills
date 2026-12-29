# safe_zone_overlay — Zona Aman Layar Video Vertikal 9:16

Peta zona aman Reels / Shorts / TikTok supaya teks, wajah, watermark, dan
cover tidak tertutup UI platform. Angka di bawah teruji dipakai produksi
tim (kanvas 1080×1920; skala 720×1280 = ×0,667).

## Kejujuran angka

Angka platform = panduan iklan konservatif (Meta/Google/TikTok ads),
bukan safe zone organik resmi. Band praktis = heuristik QA tim yang
terbukti di HP. Selalu cek final di HP sebelum posting.

## Tabel zona (1080×1920)

| Zona | x0 | y0 | x1 | y1 | Catatan |
|---|---|---|---|---|---|
| FB/IG aman (ads) | 65 | 270 | 1015 | 1250 | atas 270, bawah 670, sisi 65 |
| Shorts aman (ads) | 48 | 288 | 888 | 1248 | kanan 192 (tombol) |
| TikTok aman (ads) | 120 | 240 | 960 | 1260 | tombol kanan mulai ~y840 |
| **Inti gabungan** | **120** | **288** | **888** | **1248** | aman di 3 platform |
| **Band praktis tim** | **60** | **180** | **920** | **1560** | heuristik QA, cek HP |
| Kolom tombol kanan | 920 | 840 | 1080 | 1560 | jangan taruh teks penting |
| Eyeline wajah | — | 950 | — | 1100 | patokan mata y1020, stabil antaradegan |

Persen dari tinggi 1920: header bahaya <9,4% (y<180), inti mulai 15%
(y288), inti berakhir 65% (y1248), band praktis berakhir 81% (y1560),
caption platform di bawah ~81%.

## Aturan elemen

- **Hook/headline**: di inti aman, kira-kira y288–560. Kuning atas
  y180–288 hanya bila header HP terbukti bersih.
- **Wajah/kepala**: mata di band y950–1100 (patokan y1020); kepala jauh
  dari judul, jangan menempel header. Punch-in/geser jangan menggeser mata.
- **Teks penting**: x ≤ 888, tepi kanan kartu ≤ x920. Jarak aman kiri
  x ≥ 60 (band) / x ≥ 120 (inti gabungan).
- **Tabel/bukti**: inti aman; boleh turun ke kuning y1248–1500.
- **CTA**: x ≤ 888, dasar kartu ≤ y1500. Jangan masuk kolom kanan
  x>920, y840–1560.
- **Watermark**: kiri x≈70, y1480–1520 (di atas caption platform),
  bukan pojok kanan bawah. Sesuai brand tujuan.
- **Chip/label/progress**: y ≥ 188 atau gabung header; jangan y<180.
- **Pill bawah**: dasar ≤ y1560, idealnya ≤ y1500.
- **Cover ekor**: frame cover ditahan 1 detik di ekor video; hook
  raksasa + wajah mata terbuka harus utuh di inti aman karena cover
  yang jadi thumbnail.
- **Aksen tulisan tangan**: x ≥ 70, satu per adegan, jangan menyeberang
  kolom kanan/header.

## Cara cek frame

```sh
python3 scripts/safe_zone_overlay.py --out overlay.png          # grid transparan 1080x1920
python3 scripts/safe_zone_overlay.py --frame frame.jpg --out cek.jpg
python3 scripts/safe_zone_overlay.py --size 720x1280 --frame f.jpg --out cek.jpg
```

Tempel overlay di snapshot frame final (pembuka, tiap beat, cover ekor),
lalu nilai per elemen: di inti / kuning / merah.

## Gerbang lolos/gagal

- LOLOS: semua teks penting, wajah, watermark, CTA di inti atau band
  praktis; tidak ada yang masuk kolom tombol kanan; mata stabil.
- GAGAL: teks/wajah tertutup header/caption/tombol, watermark pojok
  kanan bawah, pill dasar > y1560, cover hook kepotong. Perbaiki
  layout dan render ulang — jangan posting dulu.
- Bukti wajib: frame bergrid + koordinat elemen yang dicek, bukan
  klaim dari storyboard.
