# Zona Aman Paket — Wajib, Jangan Jelaskan Ulang

Paket ini bagian dari skill. Agent wajib membaca dan menerapkan
sebelum storyboard/render/audit. Tidak perlu bertanya lagi soal
jarak kiri/kanan/atas/bawah.

Kejujuran: angka platform panduan iklan konservatif, bukan safe
zone organik resmi. Band praktis heuristik QA teruji HP. Cek final HP.

## Koordinat 1080x1920 (720x1280 = x0,667)

| Zona | x0 | y0 | x1 | y1 |
|---|---:|---:|---:|---:|
| Inti gabungan 3 platform | 120 | 288 | 888 | 1248 |
| Band praktis tim | 60 | 180 | 920 | 1560 |
| Kolom tombol kanan | 920 | 840 | 1080 | 1560 |
| Eyeline wajah | - | 950 | - | 1100 (patokan 1020) |

Skala 720x1280: inti x80-592 y192-832; band x40-613 y120-1040;
kolom tombol x>613 y560-1040; eyeline y633-733 patokan 680.

## Jarak wajib

- Kiri: teks/kartu/wajah penting x>=120 inti, mutlak x>=60 band.
  Kartu utama Bengkel x90-920. Jangan mepet tepi kiri.
- Kanan: teks penting x<=888, tepi kartu <=920. Kolom tombol
  x>920 y840-1560 bersih: teks, wajah, kartu, panah, label,
  karaoke, chip tidak boleh masuk/menyeberang.
- Atas: header bahaya y<180; inti mulai y288. Hook y288-560.
  Chip y>=188. Kepala jauh header/judul.
- Bawah: inti berakhir y1248; tabel boleh kuning y1248-1500;
  CTA dasar <=1500; pill dasar <=1560 ideal <=1500. Caption
  platform bawah ~y1560.
- Wajah mata y950-1100 patokan 1020 stabil antaradegan.

## Teks dalam kotak

Tidak ada teks keluar/terpotong/tertimpa kotak apa pun: chip,
form, kartu, pill, tabel, meter, label, sticky, kotak kinetik,
karaoke. Utuh ruang dalam padding aman. Panjang: wrap, shrink
font, lebarkan/pertinggi kotak, clip radius. Ukur teks terpanjang
sebelum render. Satu fokus aktif; keterangan lama keluar dulu.
Highlight/shine diagonal inset >=12px ter-clip, band atas dilarang.
Label grid/tepi yang terpotong = gagal; hapus/geser utuh zona kosong.

## Bukti crop + overlay

- Overlay grid frame final pembuka, tiap beat, penutup, cover.
- Crop zoom frame asli semua beat dan semua jenis wadah utuh
  plus padding semua sisi. Crop yang memotong wadah bukan bukti.
- Nilai per elemen inti/kuning/merah + koordinat. Satu merah/
  keluar kotak = gagal, perbaiki sampel/render ulang.
- Cover ekor: wajah mata terbuka senyum + hook utuh inti aman.
