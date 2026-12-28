# Motion Broll

Motion-graphic B-roll yang timing-nya dikunci ke kata: satu bentuk yang
tidak pernah cut, morph ukuran/sudut/warna antar state, konten berganti
dengan blur pendek, kursor menggerakkan klik/drag, gerak spring, satu
perubahan per beat omongan (±0,4–1,2 detik). Wrapper lokal baca-saja
untuk repo upstream; mekanismenya dipelajari dan di-ATM orisinal dengan
alat kita sendiri.

Wrapper lokal untuk skill `motion-broll` dari repo upstream
<https://github.com/Barty-Bart/motion-graphics> (repo 6 skill untuk
Claude Code; lisensi MIT, font Geist SIL OFL 1.1, ikon Lucide ISC —
terverifikasi dari file `LICENSE` dan `README.md` upstream pada
24 Desember 2026). Checkout baca-saja (shallow) ada di
`vendor/motion-graphics`, skill-nya di
`skills/motion-broll/` (SKILL.md, README.md, `engine/`, `scripts/`,
`reference/engine-api.md`, `examples/opus-aoe2/`). pemilik akun memilih
"Pasang motion-broll + sound-effects wrapper aja" pada 24 Desember 2026
setelah bedah lima skill reel anwarhidayat.id di
`workspace/bengkel-repo-rust/bedah-5-skill-anwarhidayat.md`.

## Cara pakai upstream (di mesin pemiliknya)

Menurut SKILL.md upstream:

1. Setup sekali: `bash $SKILL/scripts/setup.sh ./motion` — mengecek
   Node, Python 3, ffmpeg, lalu memasang Playwright + Chromium ke
   `motion/node_modules` (dan numpy lewat pip bila belum ada). Script
   engine dijalankan dengan `NODE_PATH=./motion/node_modules`.
2. Wawancara singkat: video, transkrip (SRT/VTT bertimestamp terbaik;
   teks polos perlu faster-whisper buat timestamp kata), kepadatan
   (light 2–4, medium 4–7, heavy hampir semua baris per menit), look
   (palet bawaan abu hangat/hitam/putih/aksen oranye, atau brand
   sendiri), dan yang harus dihindari/dimasukkan.
3. Inspeksi footage (`inspect_video.py`, `words.py`): resolusi, fps,
   layout full/pip/black. Timestamp kata dari SRT/VTT itu estimasi
   ±0,2 detik.
4. Rencana dulu, tunggu persetujuan sebelum menulis kode: tabel per klip
   (in–out, baris yang dicover, bentuknya ngapain di kata mana,
   treatment, alasan). Treatment dipilih per klip: full-frame cutaway
   3–10 detik, panel transparan di ruang kosong (bisa 15 detik+ satu
   morph berkelanjutan), atau tidak sama sekali. Jangan cutaway di
   detik pertama hook atau baris personal/emosional; beri ±2 detik
   wajah antar cutaway.
5. Bangun satu fragmen HTML per klip, `engine/build.py` jadi HTML
   mandiri; tiap perubahan state ditaruh di katanya (waktu lokal klip =
   waktu kata − in-point klip).
6. Cek still di kata kunci (`engine/beats.js` contact sheet), perbaiki
   yang sempit/terpotong/tidak terbaca/keluar kata, cek sekali lagi.
7. Render frame-by-frame (`engine/render.js`, motion blur 4 subframe,
   lebih lambat dari real time; panel transparan keluar ProRes 4444
   alpha .mov), nama file dari in-point timeline-nya.
8. Serah terima: klip, `TIMING.md`, `preview.mp4` (video asal dengan
   klip terpasang, audio asli), `viewer.html`, `compare.html`. Preview
   itu buat review; potongan final tetap di editor pemiliknya.

Aturan isi upstream yang sejalan dengan kita: tampilkan benda asli
subjeknya (folder, terminal, file, produk, hasil), **jangan mengarang
angka, kutipan, harga, atau hasil** — pakai bar relatif/skeleton/label
dari transkrip dan daftar mana yang ilustrasi. Satu ide per klip, pace
mengikuti omongan bukan musik. Gaya bawaan: kanvas `#E9E7E2`, tinta
`#0B0B0B`, komponen putih, satu aksen `#FF5A1F`, Geist/Geist Mono,
spring overshoot kecil, kamera zoom mengisi frame. Dilarang upstream:
easing bouncy, partikel, glow, gradasi di chrome UI, ikon campur
stroke, dead time, rasa template, data karangan.

Kebutuhan nyata: **Node, Python 3, ffmpeg** (panel transparan perlu
encoder `prores_ks`), lalu **Playwright + Chromium lokal** yang dipasang
`setup.sh` ke folder proyek, plus numpy. Transkrip bertimestamp yang
layak; teks polos butuh faster-whisper. Outputnya klip B-roll terpisah,
bukan video final utuh.

## Cara kita memakainya (ATM orisinal)

- Ambil mekanismenya buat menyerang keluhan "grafik kurang hidup":
  **satu elemen morph terus tanpa cut**, spring halus, perubahan
  mendarat tepat di kata yang diucapkan, rencana beat 0,4–1,2 detik,
  rencana ditunjukkan dan disetujui dulu baru render, cek still di kata
  kunci sebelum render penuh. Itu resep hidup yang terstruktur, bukan
  nambah ramai.
- Buat **Musthzen** (panggung krem santai): satu kartu/elemen besar yang
  morph antar beat (notifikasi → chip kata → timeline → checklist)
  mengikuti voice over, ruang kosong berani tetap, satu elemen besar
  per beat, wajah tidak tertutup, kaki keluar bawah layar, tanpa
  watermark Arissa. Kursor klik/drag gaya upstream tidak disalin
  mentah — itu identitas template mereka; ganti dengan gerakan elemen
  khas bengkel (pop overshoot, centang digambar, badge berdenyut).
- Buat **Arissa**: panel di ruang kosong atas kepala yang morph
  mengikuti kata saat master tampil, atau cutaway elemen penuh saat
  lips tidak cocok (suara saja menjelaskan) — persis aturan lips kita.
  Teks kinetic Chakra Petch Bold bilingual besar tetap, label
  ASLI vs ILUSTRASI tetap, angka bukti asli, seamless loop tetap.
- Timestamp kata presisi adalah prasyaratnya. Timing kita sekarang dari
  jeda hening/envelope (±0,15 detik); WhisperX yang sudah terpasang
  tapi belum disetup adalah jalan lokalnya, menunggu rencana ukuran
  download dan persetujuan pemilik akun.
- Pasangannya sound-effects (repo sama): tiap morph/klik/mendarat
  diberi satu SFX terukur, bukan asal tempel.

## Batas keras

- **Wrapper saja.** Checkout upstream gagal cek risiko eksekusi sistem
  saat di-clone 24 Desember 2026 (seperti skill wrapper kita
  sebelumnya). Karena itu script upstream (`scripts/setup.sh`,
  `engine/build.py`, `engine/render.js`, `engine/beats.js`,
  `scripts/inspect_video.py`, `scripts/words.py`,
  `scripts/composite.py`, `scripts/make_pages.py`) **tidak dijalankan**,
  Playwright/Chromium **tidak disetup**, tidak ada package di-install,
  konfigurasi shell/IDE tidak diubah, dan tidak ada API key
  ditambahkan. Menjalankan upstream perlu persetujuan terpisah pemilik akun
  setelah rencana setup dan ukuran download-nya jelas.
- Lisensi upstream bersih buat monetisasi: kode MIT, font Geist OFL,
  ikon Lucide ISC. Tetap jangan menyalin gaya satu-bentuk-plus-kursor,
  palet, atau contoh upstream mentah ke konten kita — mekanismenya saja
  yang di-ATM, identitas visual tetap bengkel/Musthzen.
- Status jujur: **baru terpasang sebagai wrapper, belum kepakai dan
  belum teruji.** Yang sudah kepakai dari mekanismenya adalah versi
  manual kita (elemen tampil pas kata, checklist terisi saat disebut).
  Engine morph + spring + pipeline transkrip→klip upstream belum pernah
  dijalankan di sini. Di konten, skill ini hanya boleh disebut baru
  terpasang sebagai wrapper.

## Websites

- [motion-graphics on GitHub](https://github.com/Barty-Bart/motion-graphics)
  untuk repo upstream 6 skill dan README-nya.
