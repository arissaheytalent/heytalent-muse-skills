# bengkel_episode_style — Style Episode Bengkel Repo & Rust

description: Style visual episode vertikal Bengkel Repo & Rust (acuan Weavon v8): tema liquid glass satu warna, presenter full body matte hanya saat lips pas, teks kinetic bilingual raksasa, kata pemicu, sound pass SFX, cover ekor 1 detik, safe zone, audit 5 menit.

Skill ini yang dibaca agent sebelum membuat/menilai episode Bengkel,
supaya style tidak perlu dijelaskan ulang tiap kali. Acuan visual:
`references/contact-weavon-v8.svg` (8 frame episode Weavon v8,
Sage Mint). Pasangan wajib: `dynamic_presenter_reel` (mekanisme
presenter/beat), `safe_zone_overlay` (angka zona), 
`sample_first_video_production` (sampel dulu), `sound_effects`,
`ffmpeg_finishing`.

## Kapan pakai / kapan tidak

- PAKAI: episode Bengkel Repo & Rust 9:16 (YouTube Shorts, IG/FB
  Page Bengkel) — bongkar repo/skill yang sudah diuji sendiri.
- TIDAK: FB personal Arissa (cerita harian, gaya beda), konten
  talent lain, diorama/bedah landscape (style pack sendiri).
- Satu episode = satu repo/skill, satu hook pertanyaan, satu angka
  bukti uji sendiri. Angka episode lain (mis. 97 ms Weavon) BUKAN
  aturan style — jangan dibawa ke episode baru.

## Prinsip yang tidak bisa ditawar

- Natural, realistis, bukan AI slop. Penasaran dibayar bukti uji
  sendiri, bukan clickbait kosong. Skill/repo dibahas sesudah
  dipasang + dicoba; bedakan hasil tool vs mekanisme manual kita
  vs belum terbukti.
- Klaim visual berlabel **ASLI** (hasil uji beneran) atau
  **ILUSTRASI** (mockup/peraga). Angka tidak dikarang.
- Penonton lokal + luar: caption bilingual ID+EN, teks Inggris
  kinetic RAKSASA di frame, bukan subtitle kecil.
- Tidak ada label AI visual di frame. Watermark sesuai brand
  tujuan: Bengkel `@BengkelRepoRust` (jangan watermark personal
  di channel Bengkel — terkesan reupload).
- Posting hanya sesudah pemilik akun menyetujui teks + media
  final. Audit lolos bukan izin tayang.

## Tema warna — satu warna konsisten satu video

Pilih sepaket dengan outfit presenter sebelum render, berganti
antar-episode, tidak campur dalam satu video. Layout/elemen
berganti tiap adegan di dalam warna yang sama.

| Tema | Rasa | Pernah dipakai |
|---|---|---|
| A Peach Bengkel | krem-peach hangat, aksen oranye | rea-video |
| B Sage Mint | mint pucat bersih, aksen hijau tua | Weavon v8 (contact referensi) |
| C Lavender Soft | lavender lembut | cadangan episode berikutnya |
| D Aurora | malam biru-hijau-ungu, liquid glass gelap tembus, aksen mint/cyan + ungu, teks krem terang | usulan 30 Des 2026, belum teruji render |
| E Pearl | putih mutiara krem kilau pink-biru tipis, liquid glass terang, aksen oranye bengkel, teks gelap | usulan 30 Des 2026, belum teruji render |

Palet usulan D/E (belum teruji render episode, beda dari A/B yang
sudah dipakai; uji still + cek HP dulu sebelum episode):

| Tema | Latar | Glass tint | Aksen | Teks |
|---|---|---|---|---|
| D Aurora | `#0b1026` malam, pita aurora `#2ee6a8`→`#35c4ff`→`#8b7bff` | gelap tembus `rgba(16,24,48,.55)` tepi `rgba(160,240,220,.5)` | mint/cyan `#35e0c8`, ungu `#8b7bff` | krem `#fff7ea` |
| E Pearl | `#f7f1e8` mutiara, kilau `#f6d9e8`/`#d9e8f6` sangat tipis | terang `rgba(255,252,246,.55)` tepi `rgba(190,170,150,.55)` | oranye bengkel `#ff7a00`, kuning `#ffb703` | gelap `#2b2620` |

- **D Aurora** cocok episode kota malam/teknologi/agent. Aurora
  jadi corak latar bergerak pelan (pita cahaya melengkung
  berlapis + bintang tipis), BUKAN gradient generik diam.
  Kontras teks wajib terbaca ukuran HP, wajah presenter tidak
  kalah gelap (rim/cahaya muka dijaga), label ASLI hijau tetap
  terbaca beda dari mint tema (hijau ASLI lebih jenuh + chip
  gelap di belakangnya).
- **E Pearl** cocok episode bersih/premium/refleksi. Dilarang
  putih flat generik: kilau mutiara (sapuan pink-biru sangat
  tipis) + corak/nuansa topik wajib ada. Kartu glass terang
  tepinya wajib terbaca di latar terang (tepi + bayangan halus,
  bukan kartu hilang menyatu latar).

- **Liquid glass** di semua kartu/chip/judul/meter: tembus cahaya,
  blur latar, tepi putih tipis, highlight dalam. Buktikan
  transparansinya di atas konten kontras; gelapkan tint sampai
  teks terbaca ukuran HP. Kartu putih flat generik = gagal.
- **Band highlight atas kartu DILARANG** — band terang selebar
  kartu yang nempel border atas terbaca kampul keluar kotak
  walau sudah ter-clip (ditangkap kreator dua kali 30 Des 2026
  di contoh tema D Aurora). Shine liquid glass hanya diagonal
  tipis di tengah kartu, berjarak >=12px dari semua tepi,
  ter-clip mask radius kartu inset: tidak menyentuh border,
  tidak menonjol di sudut, tidak membentuk tepi kedua. Border
  satu garis digambar terakhir. Buktikan dengan crop zoom
  sudut kartu sebelum final; kampul keluar = gagal audit.
- Background senada tema + corak/nuansa topik episode. Background
  generik (gelap grid, gradient asal) dilarang.
- Aksen oranye bengkel `#ff7a00`, kuning sorotan `#ffb703`, krem
  `#fff7ea`; hijau khusus label ASLI supaya penonton hafal artinya.
- Outfit presenter nyambung tema (aksen outfit = warna tema),
  sama persis pembuka dan penutup. Kaos berlogo Bengkel
  proporsional boleh tanpa watermark terpisah.

## Tipografi

- **Chakra Petch Bold**: hook/teks raksasa/angka bukti.
- **Inter**: teks pendukung isi kartu. **Monospace**: kode/perintah saja.
- **Caveat** (tulisan tangan): aksen margin satu per adegan
  ("beneran diuji!", panah coretan), jangan buat teks utama.
- Teks kinetic maks ±3 kata sekali tampil, kata penting
  diwarnai/dibesarkan mengikuti suara. Satu fokus teks per beat;
  headline lama keluar sebelum yang baru masuk.
- Lapisan: latar → teks raksasa → presenter. Kata besar boleh
  lewat di belakang kepala/badan, bagian terbacanya tetap bersih.

## Layout zona (kanvas 1080×1920, skala 720×1280 = ×0,667)

Angka penuh + skrip cek di `safe_zone_overlay`. Kunci style-nya:

- **CARD_L=90, CARD_R=920** untuk SEMUA kartu utama/tabel glass
  (header, kartu bukti, meter, checklist, cover). Garis progress
  90–920. Kartu dari aset lain diukur bbox native-nya lalu
  diskala+offset sampai tepinya jatuh persis 90/920 — jangan
  diskala asal (pelajaran Weavon v7→v8).
- Header glass di atas: chip ASLI/ILUSTRASI + titik progress +
  penomoran `01/05`. Dasar header ~y530 → progress y546–556 →
  aksen Caveat/chip y573–657 → kartu utama mulai ~y700.
- Jarak antar kartu tetap (±38px), dasar kartu ≤ y1500, tidak
  ada elemen menimpa elemen lain. Tiap elemen zonanya sendiri:
  judul, chip, konten, label, CTA.
- Watermark mulai x90 segaris tepi kiri kartu, y±1532, font ±28:
  di atas caption platform (y>1560 bahaya), tidak nyenggol chip.
- Chip/bubble CTA boleh inset, tepi kanan ≤ x920, tidak masuk
  kolom tombol kanan (x>920, y840–1560), tidak menimpa watermark.
- Inti aman x120–888 y288–1248; band praktis x60–920 y180–1560.
  Eyeline mata y950–1100 (patokan y1020), stabil antaradegan.
  Kepala presenter jauh dari judul, jarak aman kiri ada.

## Presenter

- **Full body** kepala sampai sepatu bermargin, dua tangan utuh,
  **tanpa frame bulat** sebagai bawaan. Lingkaran glass HANYA
  perbaikan klip sumber yang terpotong (seperti Weavon v8:
  bahu nempel garis bulat, potongan tangan tidak terlihat).
  Master utuh tampil utuh.
- Mic wireless kecil hitam di kerah tengah dada, terlihat jelas.
  Bukan mic genggam besar, bukan headset.
- Matte/cutout alpha (RVM): cek halo rambut/bahu/tangan/sepatu
  di ukuran HP + zoom 2×. Wajah dari karakter/referensi asli,
  bukan generate dari deskripsi teks.
- **Hanya tampil saat lips pas.** Pembuka + penutup saja;
  tengah episode suara + grafik bukti yang menyala tepat saat
  disebut. Dialog selesai = presenter keluar diganti slide/konten
  membesar ke tengah — jangan bengong diam sementara suara jalan
  (koreksi rea-video detik 6–7).
- Lips diretime per frasa ke timing narasi terukur, bukan stretch
  rata. Nilai per frasa; jujur bila baru pas tingkat frasa/kata
  kunci, bukan kata-per-kata. Suara final = suara talent
  terkunci; suara master hanya gerakan/ekspresi/timing.
- Pose akhir penutup meniru pose awal pembuka buat loop.
  Transisi masuk/keluar halus kontinu, tidak ada frame kosong
  atau kedip fade.

## Beat, gerak, transisi

- Tabel beat sebelum render: narasi per beat, visual yang
  membuktikan kalimatnya, **kata pemicu**, teks EN kinetic,
  label ASLI/ILUSTRASI. Elemen menyala/masuk tepat saat kata
  pemicunya disebut — daftar/tabel jangan tampil jadi satu slide
  utuh sementara suara berjalan.
- Tidak ada adegan diam >3 detik; visual baru bermakna tiap
  1–2 detik nempel kata. Uji tiap beat: mute tetap kebaca
  perubahannya, hapus teks tetap kebaca kejadiannya, frame beku
  tidak sepi kosong di bawah kartu kecil generik.
- Token gerak dikunci (durasi, easing, skala) dan dipakai ulang
  antar-beat, bukan rasa baru tiap elemen.
- Hook pertanyaan detik pertama, wajah + hook raksasa kebaca
  tanpa suara (tes bisu 3 detik), suara masuk dari detik 0.
- Penutup: payoff jelas dan/atau **seamless loop** balik ke hook
  (pose, latar, kalimat terakhir mengalir ke kalimat pertama).
  Pengecualian cover ekor di bawah mengubah loop jadi end-card
  1 detik — itu disengaja, sebut apa adanya.

## Audio + sound pass (wajib)

- Narasi utuh dulu, timing per kata terukur (faster-whisper
  lokal), tidak ada kata hilang; kata terdengar lain ditandai
  buat cek telinga pemilik akun.
- Mastering **-14 LUFS, true peak ≤-1 dBTP**, diukur ulang di
  render final. (Weavon v8 warisan -16,3 LUFS bukan patokan.)
- **Sound pass standar Weavon v8**: whoosh tiap ganti beat, pop
  kartu/chip muncul, click centang/tombol, riser meter naik,
  impact cover. Cue nempel gerakan visualnya, SFX CC0 pelan
  jauh di bawah suara (±10 dB di bawah VO). Episode tanpa SFX
  = belum final. Musik (bila ada) sangat pelan di bawah suara;
  satu kata tertutup musik = level turun/ganti.
- Agent tidak mendengar seperti manusia: transkrip + loudness +
  timing cue = QA lapis kedua; sebut detik persis yang perlu
  dicek telinga pemilik akun.

## Cover + paket posting

- **Cover gaya A** siap sebelum upload: wajah mata terbuka
  besar, hook raksasa bilingual, chip CTA, watermark brand
  benar, badge rata x90.
- Cover **ditahan 1 detik di ekor video** supaya frame-nya bisa
  dipilih jadi thumbnail Shorts/cover reel saat upload.
- Caption bilingual ID+EN + komentar info repo (tautan, lisensi,
  jalur coba, angka uji sendiri) disiapkan sejak naskah.
  Judul YouTube <60 karakter, nama repo di depan.
- Story pendamping IG/FB sepaket posting. Urutan tayang:
  YouTube dulu → jeda nyata → IG → FB Page Bengkel. Tidak
  diborong bersamaan, CTA divariasikan antar-episode.
- Pratinjau kecil dulu buat pemilik akun, HD menyusul.

## Contoh beat (pola, bukan naskah salin)

| Beat | Narasi (pola) | Visual bukti | Kata pemicu | Teks EN |
|---|---|---|---|---|
| Hook | "<repo> ini <klaim>?" | presenter + angka raksasa di belakang badan | nama repo | "<CLAIM>?" |
| Bukti | "kami uji sendiri, <angka>" | kartu ASLI, meter naik ke angka asli | angka disebut | "WE TESTED IT" |
| Isi | fitur/batas satu-satu | checklist menyala per item | tiap item | label per item |
| Batas jujur | "tapi masih <cacat>" | kartu ILUSTRASI/asli batas, Caveat coretan | kata batas | "STILL YOUNG" |
| CTA | "komen <kata>, repo apa lagi?" | presenter balik, chip CTA, cover ekor | kata kunci | "COMMENT <WORD>" |

## Gerbang lolos — audit 5 menit sebelum publish

Semua harus ya; satu tidak = perbaiki/render ulang:

1. Tes bisu 3 detik: wajah, hook, gerak kebaca tanpa suara.
2. Mute + hapus teks: tiap beat tetap kebaca kejadiannya.
3. Safe zone overlay di frame final: kartu 90/920, watermark
   x90, tidak ada teks di header/caption/kolom tombol, eyeline
   stabil, cover ekor utuh.
4. Presenter: full body utuh (atau lingkaran perbaikan beralasan),
   tangan utuh, mic kerah, matte bersih, lips per frasa lolos,
   keluar tepat dialog selesai.
5. Satu warna tema konsisten, liquid glass terbukti, tanpa band highlight atas,
   shine diagonal inset tidak menyentuh border (cek crop zoom sudut), Caveat
   satu aksen per adegan, tidak ada tumpukan elemen.
6. Audio terukur -14 LUFS/TP ≤-1, sound pass cue nempel beat,
   detik cek telinga disebut.
7. Label ASLI/ILUSTRASI benar, angka bukti asli, batas jujur
   tidak dipotong.
8. Watermark brand tujuan benar, caption bilingual, cover A +
   ekor 1 detik, komentar repo siap, Story siap.
9. Payoff/loop dicek di file render, bukan diasumsikan.
10. Persetujuan pemilik akun atas teks + media final — gerbang
    terakhir, bukan formalitas.

## Batas jujur acuan Weavon v8

Contact referensi membuktikan layout/token style, bukan
kesempurnaan: presenter v8 masih lingkaran perbaikan (bukan full
body bawaan sekarang), lips tingkat frasa, audio warisan
-16,3 LUFS, beberapa frame tengah ruang kosongnya besar.
Episode baru wajib lebih rapat dari acuan, bukan menyalin
kekurangannya.
