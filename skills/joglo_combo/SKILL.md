---
name: joglo_combo
description: >
  Joglo Combo: bangun scene joglo 3D-look 100% render-by-code dengan tangga
  kumulatif 8 step (geometri, shadow, tekstur prosedural, normal shading,
  weathering, instancing daun, fog, color grade + kolam pantulan) lalu combo
  7 trik kota (roughness, AO blob, translucency, bloom, HDRI prosedural,
  pollen, motion blur afterimage). Satu scene kamera terkunci, geometri sama
  persis antar tahap, angka asli terukur, label ASLI vs pengganti jujur.
  Skrip PIL+ffmpeg jalan lokal tanpa kuota generate. Teruji render sampel.
---

# joglo_combo — Joglo 100% Kode, 8 Step + 7 Trik

Resep membuktikan klaim "scene ini 100% dibikin pakai kode" secara jujur:
satu scene, kamera terkunci, geometri **tidak berubah** antar tahap — yang
bertambah hanya lapisan tekniknya. Kalau geometri berubah antar frame tahap,
itu bukan tangga kumulatif, itu gambar lain.

## Tangga 8 step (kumulatif, urutan jangan dilompat)

1. **Geometri** — bentuk joglo polos abu: atap bertingkat + mustaka, badan, tiang.
2. **Shadow** — bayangan kontak di tanah, bangunan "duduk".
3. **Tekstur prosedural** — papan kayu, garis genteng, rumput; atau tekstur
   foto CC0 (mis. Poly Haven) bila mau naik kelas — sebut sumbernya.
4. **Normal shading** — sisi terang/gelap atap dan dinding mengikuti arah cahaya.
5. **Weathering** — bercak usia deterministik (seed tetap) di kayu dan genteng.
6. **Instancing daun** — ribuan kartu daun dari satu geometri; hitung dan
   sebut angkanya (uji tim: 31.042 kartu daun, ±294 ribu tris di versi 3D).
7. **Fog** — gunung/latar memudar ke warna langit, kedalaman terbaca.
8. **Color grade + kolam** — grade hangat konsisten satu video, pantulan di air.

## Combo 7 trik kota (yang cocok saja, label pengganti jujur)

Roughness PBR · AO blob · translucency emissive · bloom · HDRI prosedural ·
partikel pollen · motion blur afterimage. Teknik yang diganti versi murah
**wajib berlabel pengganti** di video/deskripsi (AO blob bukan SSAO,
translucency emissive bukan SSS, HDRI prosedural bukan HDRI foto,
afterimage bukan motion blur vektor). Bloom + translucency paling terasa.

## Skrip bawaan

`scripts/joglo_combo.py` — render prosedural PIL + ffmpeg, tanpa aset
eksternal, deterministik (seed 42):

```sh
python3 scripts/joglo_combo.py --out sampel.mp4                 # 360x640 4 dtk
python3 scripts/joglo_combo.py --out final.mp4 --w 720 --h 1280 --dur 12
python3 scripts/joglo_combo.py --still tahap.png --step 8 --tricks 7
```

Sampel teruji: 360×640, 4 detik, 96 frame, tangga 8 step lalu 7 trik
menyala satu-satu dengan label tahap. Versi produksi 3D (Three.js) memakai
resep yang sama; skrip ini jalur 2D cepat buat bukti konsep dan bahan episode.

## Aturan episode

- Hook angka dulu ("100% kode?"), payoff jujur: cahaya naik, hijau hidup,
  tapi sebut batasnya (belum fotoreal, gunung flat, interior kosong).
- Angka wajib hasil ukur sendiri: kartu daun, tris, detik render.
- Satu warna tema konsisten, teks penting di zona aman (lihat
  `safe_zone_overlay`), presenter hanya saat lips pas.
- Jangan posting tanpa persetujuan pemilik akun atas teks + media final.
- Watermark sesuai brand tujuan; label AI dari platform, bukan di frame.

## Batas

- Hasil skrip 2D = diorama ilustrasi, bukan fotoreal dan bukan 3D sungguhan;
  labeli apa adanya. Naik kelas = tekstur foto CC0 + mesh 3D + PBR asli.
- Resep 8 step terinspirasi reel publik kreator lain; scene, kode, dan angka
  di skill ini hasil bangun dan uji sendiri, bukan salinan.
