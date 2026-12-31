# bengkel_episode_style — Style Episode Bengkel Repo & Rust

description: Style visual episode vertikal Bengkel Repo & Rust (acuan Weavon v8): tema liquid glass satu warna + tema khas background menggambarkan logo/jenis dibahas, presenter hanya saat lips pas baju sablon sama pembuka-penutup-cover, teks kinetic bilingual raksasa, persentase kinetik + suara interaktif, cover senyum di belakang/ekor buat thumbnail, safe zone, audit 5 menit.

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
- Tidak ada label AI visual di frame. Tanpa watermark teks:
  sablon logo kaos master penanda brand (pemilik akun 30 Des 2026);
  jangan watermark personal di channel Bengkel.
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
- **Tema khas background sesuai tema yang dibahas (wajib, koreksi
  pemilik akun 31 Des 2026):** motif background menggambarkan logo atau
  jenis repo/skill-nya, terbaca tanpa membaca teks kartu — bukan
  cuma warna senada outfit. Contoh lolos: Sculta outline gear
  oranye semua frame + gear hero; rea-video perforasi filmstrip
  atas-bawah; Winc gutter nomor baris editor 1→41 juta + jendela
  `big.log`; Weavon gutter binary 0/1 + jendela/lembar
  `dokumen.pdf` label PDF. Motif konsisten pembuka–isi–penutup,
  hanya di zona kosong: tidak menutup wajah/sablon/kartu/karaoke,
  tidak masuk kolom tombol x>920. Latar polos satu warna tanpa
  motif jenis = belum final.
- Aksen oranye bengkel `#ff7a00`, kuning sorotan `#ffb703`, krem
  `#fff7ea`; hijau khusus label ASLI supaya penonton hafal artinya.
- Outfit presenter nyambung tema (aksen outfit = warna tema),
  sama persis pembuka dan penutup. Standar master kaos sablon
  logo Bengkel: **baju pembuka = penutup = cover sama persis**
  (sablon/rambut/mic/framing dicek berdampingan; beda baju =
  gagal). Sablon logo penanda brand, tanpa watermark teks.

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
- **Tidak ada teks keluar kotak apa pun (wajib, koreksi pemilik akun
  31 Des 2026, Weavon v17 detik 32–33 chip persentase bawah):**
  teks di dalam chip, form, kartu, pill, tabel, meter, label,
  dan kotak kinetik harus utuh di dalam ruang dalam kotaknya
  dengan padding aman — tidak menembus tepi, tidak kepotong,
  tidak menimpa border. Teks panjang di-wrap, font di-shrink
  sampai muat, atau kotak dilebarkan; shine/highlight ter-clip
  inset. Satu fokus keterangan aktif, keterangan lama keluar
  dulu sebelum yang baru masuk. Bukti: crop zoom frame asli
  render final semua beat, termasuk chip kinetik saat bergerak;
  satu teks keluar kotak = gagal audit.

## Layout zona (kanvas 1080×1920, skala 720×1280 = ×0,667)

**Paket zona aman sudah termasuk skill ini** — baca
`references/zona-aman-paket.md` sebelum storyboard/render/audit,
skrip cek `references/safe_zone_overlay.py`. Jangan minta
dijelaskan ulang. Ringkas wajib: inti x120–888 y288–1248,
band x60–920 y180–1560, kolom tombol x>920 y840–1560 bersih,
kiri inti x≥120/mutlak x≥60, kanan teks x≤888/kartu ≤920,
atas bahaya y<180, bawah pill ≤y1560. Skala 720 batas kanan
x613. Teks utuh dalam kotak wrap/shrink/clip, crop zoom wadah
utuh semua beat/jenis wadah. Angka penuh:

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
- Tanpa watermark teks (sablon logo penanda brand).
- Chip/bubble CTA boleh inset, tepi kanan ≤ x920, tidak masuk
  kolom tombol kanan (x>920, y840–1560).
- Inti aman x120–888 y288–1248; band praktis x60–920 y180–1560.
  Eyeline mata y950–1100 (patokan y1020), stabil antaradegan.
  Kepala presenter jauh dari judul, jarak aman kiri ada.

## Presenter

- Framing master template utuh bermargin (set repo/Rust/skill/
  kode, sepinggang, rambut tergerai, mic sama), **tanpa frame
  bulat**, tidak melayang/terpotong. Lingkaran glass HANYA
  perbaikan klip sumber yang terpotong.
- Mic wireless kecil hitam di kerah tengah dada, terlihat jelas.
  Bukan mic genggam besar, bukan headset.
- Matte/cutout alpha (RVM): cek halo rambut/bahu/tangan/sepatu
  di ukuran HP + zoom 2×. Wajah dari karakter/referensi asli,
  bukan generate dari deskripsi teks.
- **Hanya tampil saat lips pas.** Pembuka + penutup saja;
  **isi episode tanpa karakter sama sekali** — tabel/kartu/grafik,
  persentase kinetik, karaoke Caveat per kata pill x90–920
  menyala tepat saat kata diucapkan. Dialog selesai = presenter
  keluar, jangan bengong diam sementara suara jalan.
- **Lips onset kata master + suara normal (wajib):** pembuka
  master native cut tepat dialog selesai sebelum senyum, penutup
  master native penuh sesudah materi, dialog kata master apa
  adanya, tanpa retime/stretch/freeze/warp. Suara pembuka-penutup
  suara Rissa sama persis narasi, speed normal, tanpa
  atempo/pitch/speed-up, rantai EQ/kompresor/gain/limiter sama;
  timing hanya offset chunk di jeda antarfrasa menyamakan onset
  kata suara ke onset kata master asli per frasa. Bukti strip
  mulut+waveform; rasa akhir telinga pemilik akun.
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
  Cover di belakang/ekor video menjadi frame thumbnail, pembuka master native agar lips tidak meleset.

## Audio + sound pass (wajib)

- Narasi utuh dulu, timing per kata terukur (faster-whisper
  lokal), tidak ada kata hilang; kata terdengar lain ditandai
  buat cek telinga pemilik akun.
- Mastering **-14 LUFS, true peak ≤-1 dBTP**, diukur ulang di
  render final. (Weavon v8 warisan -16,3 LUFS bukan patokan.)
- **Persentase kinetik + suara interaktif wajib (koreksi pemilik akun
  31 Des 2026):** angka/persentase bukti tampil besar sebagai
  chip kinetik bergerak/hitung naik sejalan angka kartu saat
  disebut, bukan angka diam kecil saja. Suara interaktif nempel
  geraknya: tick pitch naik tiap hitungan kinetik, ding saat
  angka mendarat, pop beat utama, whoosh ganti beat, click
  centang/tombol, riser meter naik, impact cover. SFX pelan di
  bawah suara (±10 dB di bawah VO) tapi terasa; terlalu pelan
  sampai hilang = belum final (Weavon v16→v17). Episode tanpa
  SFX = belum final. Musik sangat pelan di bawah suara; satu
  kata tertutup musik = level turun/ganti.
- Agent tidak mendengar seperti manusia: transkrip + loudness +
  timing cue = QA lapis kedua; sebut detik persis yang perlu
  dicek telinga pemilik akun.

## Cover + paket posting

- **Cover gaya A** siap sebelum upload: wajah **mata terbuka +
  ekspresi senyum** besar (frame terbaik per 0,1 detik dari
  master, mata tertutup/manyun ditolak; acuan senyum Sculta
  lolos pemilik akun 31 Des 2026), baju kaos sablon sama
  pembuka-penutup, hook raksasa bilingual, chip CTA, badge
  rata x90, tanpa watermark teks.
- Cover **dibuat di belakang/ekor video ±1 detik** supaya bisa
  dipilih jadi thumbnail Shorts/cover reel saat upload dan lips
  pembuka master tidak meleset (koreksi pemilik akun 31 Des 2026).
  Cover dinilai pemilik akun dulu sebelum dipasang ke ekor;
  memasangnya tidak menggeser isi/audio/lips.
- Caption bilingual ID+EN + komentar info repo (tautan, lisensi,
  jalur coba, angka uji sendiri) disiapkan sejak naskah.
  Judul YouTube <60 karakter, nama repo di depan.
- Story pendamping IG/FB sepaket posting. Urutan tayang:
  YouTube dulu → jeda nyata → IG → FB Page Bengkel. Tidak
  diborong bersamaan, CTA divariasikan antar-episode.
- **Jadwal terkunci: YouTube 14.30 WIB, IG + Story 19.30 WIB**
  hari tayang. **Yang sudah terjadwal langsung posting tepat
  waktu tanpa konfirmasi ulang** (pemilik akun 31 Des 2026), laporkan
  link sesudah live; hanya jadwal yang pemilik akun kunci, episode
  belum lolos tetap menunggu persetujuan.
- Pratinjau kecil dulu buat pemilik akun, HD menyusul.

## Contoh beat (pola, bukan naskah salin)

| Beat | Narasi (pola) | Visual bukti | Kata pemicu | Teks EN |
|---|---|---|---|---|
| Hook | "<repo> ini <klaim>?" | presenter + angka raksasa di belakang badan | nama repo | "<CLAIM>?" |
| Bukti | "kami uji sendiri, <angka>" | kartu ASLI, meter naik ke angka asli | angka disebut | "WE TESTED IT" |
| Isi | fitur/batas satu-satu | checklist menyala per item | tiap item | label per item |
| Batas jujur | "tapi masih <cacat>" | kartu ILUSTRASI/asli batas, Caveat coretan | kata batas | "STILL YOUNG" |
| CTA | "komen <kata>, repo apa lagi?" | presenter balik, chip CTA, cover belakang | kata kunci | "COMMENT <WORD>" |

## Gerbang lolos — audit 5 menit sebelum publish

Semua harus ya; satu tidak = perbaiki/render ulang:

1. Tes bisu 3 detik: wajah, hook, gerak kebaca tanpa suara.
2. Mute + hapus teks: tiap beat tetap kebaca kejadiannya.
3. Safe zone overlay di frame final: kartu 90/920, tanpa
   watermark teks, tidak ada teks di header/caption/kolom tombol, eyeline
   stabil, cover belakang utuh. Crop zoom frame asli semua beat:
   tidak ada teks keluar kotak chip/form/kartu/pill/tabel apa
   pun (wrap/shrink/clip terbukti, termasuk chip kinetik).
4. Presenter: framing master utuh, mic kerah, matte bersih,
   lips onset kata master suara normal lolos (strip waveform),
   isi tanpa karakter, keluar tepat dialog selesai.
5. Satu warna tema konsisten + tema khas background
   menggambarkan logo/jenis dibahas (terbaca tanpa teks kartu),
   liquid glass terbukti, tanpa band highlight atas, shine
   diagonal inset tidak menyentuh border (cek crop zoom sudut),
   Caveat satu aksen per adegan, tidak ada tumpukan elemen.
6. Audio terukur -14 LUFS/TP ≤-1, persentase kinetik bergerak
   sejalan angka kartu + suara interaktif (tick/ding/pop)
   nempel beat, detik cek telinga disebut.
7. Label ASLI/ILUSTRASI benar, angka bukti asli, batas jujur
   tidak dipotong.
8. Baju pembuka = penutup = cover sama persis, caption
   bilingual, cover A senyum mata terbuka di belakang/ekor buat
   thumbnail, komentar repo siap, Story siap.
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
