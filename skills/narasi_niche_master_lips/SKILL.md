# narasi_niche_master_lips — Niche, Narasi, Master Pembuka-Penutup, Lips Pas

description: Alur konten utuh dari cari niche sampai episode jadi: riset kandidat niche dipilih pemilik akun, uji sendiri satu repo/skill satu angka bukti, susun narasi hook-angka-bukti-batas-payoff-CTA per beat kata pemicu, gabung video master pembuka-penutup pemberian pemilik akun dengan dialog apa adanya, suara normal tanpa atempo, lips disamakan onset kata master, cover senyum di ekor, audit sebelum posting.

Skill pasangan wajib: `bengkel_episode_style` (visual/tema khas/
safe zone/audit), `safe_zone_overlay` (angka zona),
`sample_first_video_production` (sampel dulu), `framework_picker`
(pilih framework narasi), `ffmpeg_finishing` (mastering).
Skill ini mengatur ISI dan URUTAN KERJA; style visual tetap
di `bengkel_episode_style`, jangan diduplikasi/dilawan.

## Urutan kerja — tidak boleh dibalik

Render adalah langkah terakhir. Urutan gerbang:

0. **Kandidat niche** → pemilik akun memilih.
1. **Uji sendiri** repo/skill terpilih → angka bukti asli.
2. **Kertas narasi + tabel beat** → dinilai.
3. **Sampel** beat tersulit + lips pembuka-penutup → dinilai.
4. **Render utuh** → audit → persetujuan pemilik akun → jadwal.

Melewati gerbang (render dulu, mikir belakangan; naskah tanpa
angka uji; master dipasang sebelum narasi kunci) = gagal,
kembali ke gerbang yang dilewati.

## Gerbang 0 — Cari niche, pemilik yang memilih

- Riset tren nyata (platform target, 7–30 hari terakhir):
  format yang naik, pertanyaan penonton yang belum terjawab,
  repo/skill/topik yang bisa DIUJI SENDIRI minggu ini.
- Kirim **3–5 kandidat niche**, bukan satu keputusan sepihak.
  Tiap kandidat satu baris tabel:

  | Kandidat | Audiens | Hook angka yang bisa dibuktikan | Tema khas background | Seri lanjutannya | Risiko |
  |---|---|---|---|---|---|

  Skor jujur: bisa diuji sendiri? angka buktinya apa? tema
  khasnya terbaca tanpa teks? lisensi aman? bisa jadi seri
  10 episode tanpa mengarang? audiens lokal+luar?
- **Pemilik akun memilih niche.** Sebelum dipilih: jangan
  produksi, jangan render, jangan janji jadwal. Radar tren
  hanya laporan sampai pemilik bilang lanjut.
- Niche terpilih dikunci tertulis: satu kalimat janji channel,
  siapa penontonnya, apa yang TIDAK dibahas (jangan campur
  niche talent/brand lain).

## Gerbang 1 — Uji sendiri, satu angka bukti

- Satu episode = satu repo/skill/topik, satu hook pertanyaan,
  **satu angka bukti hasil uji sendiri**.
- Pasang + coba dulu sebelum dibahas. Catat: versi, perintah,
  hasil terukur, waktu, batas/gagalnya. Bedakan tegas: hasil
  tool sendiri vs mekanisme manual kita vs klaim repo vs
  belum terbukti. Klaim repo berlabel **KLAIM REPO**, visual
  hasil uji **ASLI**, mockup/peraga **ILUSTRASI**.
- Angka tidak dikarang, tidak dibulatkan jadi lebih hebat,
  tanggal potret data disebut. Lisensi dicek sebelum episode;
  lisensi tidak jelas = pelajari tekniknya saja, jangan salin.

## Gerbang 2 — Susun narasi (kertas dulu)

Struktur wajib, urut, tidak ada yang dipotong:

1. **Hook (detik 0–3):** satu pertanyaan berisi angka bukti.
   Pola: "<repo/topik> ini <klaim angka>, beneran?" Wajah +
   hook raksasa terbaca tanpa suara. Bukan janji kosong,
   bukan clickbait yang tidak dibayar isi.
2. **Bukti:** "kami uji sendiri" + angka asli + cara ujinya
   singkat. Persentase kinetik bergerak sejalan angka kartu.
3. **Isi:** fitur/langkah satu-satu, tiap kalimat satu beat,
   visual membuktikan kalimatnya tepat di **kata pemicu**.
4. **Batas jujur:** cacat/kekurangan nyata disebut apa adanya
   ("tapi masih muda", "belum dicetak beneran"). Batas yang
   dipotong demi terlihat hebat = gagal.
5. **Payoff:** menjawab hook dengan angka/kesimpulan uji,
   bukan mengulang hook.
6. **CTA:** komen kata kunci + pertanyaan episode berikutnya.
   CTA divariasikan antar-episode, tidak comment-bait kosong.

Aturan kalimat:

- Kalimat pendek, satu peristiwa per kalimat, bahasa santai
  natural seperti manusia — bukan brosur, bukan AI slop.
- Total narasi isi ±45–55 detik (episode utuh 50–65 detik
  dengan master pembuka-penutup-cover).
- Tiap beat ditulis di tabel sebelum render:

  | Beat | Detik | Narasi persis | Visual bukti | Kata pemicu | Teks EN kinetic | Label |
  |---|---|---|---|---|---|---|

- Teks Inggris kinetic RAKSASA per beat (penonton luar),
  caption bilingual ID+EN + komentar info repo disiapkan
  sejak naskah. Judul <60 karakter, nama repo di depan.
- Uji kertas: mute tetap kebaca urutannya, hapus teks tetap
  kebaca kejadiannya, payoff menjawab hook. Cek otomatis:
  `scripts/cek_narasi.py naskah.md` (struktur + dialog master
  utuh). Lolos skrip bukan lolos rasa — tetap dinilai manusia.

## Master pembuka-penutup pemberian pemilik akun

Pemilik akun memberi video master pembuka dan penutup
(karakter/outfit/voice sudah dikunci di master itu). Tugas
penyusun: menggabungkan, BUKAN membuat ulang presenter.

- **Dialog master dipakai apa adanya, kata per kata.** Jangan
  menulis ulang, memotong kata, atau memaksakan kata baru ke
  mulut master. Narasi isi menyambung sesudah pembuka dan
  berhenti sebelum penutup; tema/judul disebut saat masuk isi,
  bukan di pembuka generik.
- Catat tiap master: dialog persis, durasi, onset tiap
  frasa/kata (dari envelope audio master + gerakan mulut),
  titik dialog selesai sebelum senyum diam, baju/rambut/mic/
  framing. **Baju pembuka = penutup = cover sama persis**;
  beda baju = minta master baru, jangan ditambal.
- Pembuka: master native, cut tepat dialog selesai sebelum
  senyum/pose diam. Penutup: master native penuh sesudah
  materi selesai. **Tanpa retime/stretch/freeze/warp** —
  menggeser video menggeser lips.
- **Isi episode tanpa karakter sama sekali**: tabel/kartu/
  grafik/persentase kinetik/karaoke per kata. Presenter hanya
  pembuka-penutup saat lips pas.

## Suara + lips dipaskan (onset kata master)

- Suara pembuka-penutup = suara final yang sama persis dengan
  narasi isi, **speed normal, tanpa atempo/pitch/speed-up**.
  Mempercepat suara mengejar mulut mengubah timbre = ditolak.
  Rantai EQ/kompresor/gain/limiter sama di semua segmen;
  level segmen rata (cek LUFS per segmen, selisih kecil).
- Timing hanya dengan **offset chunk suara di jeda diam
  antarfrasa**, menyamakan onset kata suara ke **onset kata
  master asli per frasa**. Jangan menyamakan ke pra-artikulasi/
  senyum awal master, jangan menggeser semua frasa seragam —
  ukur per frasa (pelajaran rea-video: geser seragam
  memperparah desync).
- Bukti wajib: strip mulut + waveform pembuka dan penutup,
  onset suara vs onset master terukur (target selisih
  ≤0,15 detik per frasa). Agent tidak mendengar seperti
  manusia: sebut detik persis untuk cek telinga pemilik akun.
- Suara interaktif nempel beat: tick pitch naik hitungan
  kinetik, ding angka mendarat, pop beat, whoosh ganti beat.
  Musik sangat pelan di bawah suara. Mastering -14 LUFS,
  true peak ≤-1 dBTP, diukur di render final.

## Gabung jadi konten utuh

Urutan final: **pembuka master → isi (tanpa karakter) →
penutup master → cover senyum ±1 detik di ekor** (buat
thumbnail, lips pembuka tidak meleset).

- Tema khas background menggambarkan logo/jenis yang dibahas,
  konsisten pembuka–isi–penutup, satu warna tema satu video
  (detail: `bengkel_episode_style`).
- Tidak ada teks keluar kotak chip/form/kartu/pill/tabel:
  wrap/shrink/clip, keterangan lama keluar dulu, bukti crop
  zoom frame asli semua beat.
- **Paket zona aman sudah termasuk skill ini** — baca
  `references/zona-aman-paket.md` sebelum kertas/sampel/render,
  skrip `references/safe_zone_overlay.py`. Jangan minta
  dijelaskan ulang. Inti x120–888 y288–1248, band x60–920
  y180–1560, kolom tombol x>920 y840–1560 bersih dari teks/
  wajah/kartu/panah/karaoke. Kiri x≥120 inti/mutlak x≥60,
  kanan teks x≤888 kartu x90–920, atas y<180 bahaya, bawah
  pill ≤y1560, eyeline y950–1100. Skala 720 batas x613.
  Karaoke pill x90–920. Crop zoom wadah utuh semua beat.
  Tanpa watermark teks bila sablon/logo master penanda brand.
- Cover: wajah mata terbuka ekspresi senyum dari frame master
  terbaik, hook bilingual raksasa, chip CTA, dinilai pemilik
  akun sebelum dipasang ke ekor.

## Gerbang sampel, audit, posting

- Sampel dulu: beat tersulit (angka kinetik/teks terpanjang)
  + lips pembuka-penutup, 5–10 detik, dinilai sebelum render
  utuh. Sampel gagal = perbaiki di sampel, bukan render penuh
  berharap beres.
- Audit 5 menit `bengkel_episode_style` semua ya, termasuk
  crop zoom teks dalam kotak dan strip lips.
- Posting hanya sesudah pemilik akun menyetujui teks + media
  final. Jadwal terkunci YouTube 14.30 WIB, IG+Story 19.30
  WIB; yang sudah terjadwal langsung posting tepat waktu
  tanpa konfirmasi ulang, laporkan link sesudah live.
- Satu episode satu hari, jeda nyata antarplatform, jangan
  borong remake/upload serentak bermaster sama.

## Kegagalan yang dilarang (pelajaran nyata)

- Render dulu, narasi menyusul; visual tidak membuktikan kalimat.
- Mengarang angka/rute/fakta tempat; klaim mendahului bukti frame.
- Mengubah dialog master atau memaksakan kata tak sesuai lips.
- Mempercepat suara (atempo) mengejar mulut.
- Presenter tampil di isi / tanpa kaos-brand yang sama.
- Tema background generik polos; teks keluar kotak; cover di
  awal menggeser lips; watermark dobel.
- Memilih niche sendiri tanpa pemilik akun; membahas skill
  yang belum dipasang/dicoba.

Contoh kertas terisi: `references/contoh-kertas-narasi.md`.
