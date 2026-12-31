# Changelog

## 2026.12.31 — paket zona aman di skill Bengkel + narasi
- `bengkel_episode_style` dan `narasi_niche_master_lips` kini
  membawa `references/zona-aman-paket.md` + skrip overlay:
  jarak kiri/kanan/atas/bawah, inti/band/kolom tombol,
  teks utuh dalam kotak, crop zoom wadah utuh.
- Agent tidak perlu dijelaskan ulang zona tiap episode.
- Total tetap 36 skill.

## 2026.12.31 — skill narasi_niche_master_lips, total 36
- +1 skill orisinal `narasi_niche_master_lips`: alur konten utuh
  cari niche (3-5 kandidat, pemilik akun memilih) → uji sendiri
  satu angka bukti → kertas narasi hook-angka-bukti-batas-payoff-CTA
  per beat kata pemicu → gabung master pembuka-penutup pemberian
  pemilik akun dialog apa adanya → suara normal tanpa atempo,
  lips onset kata master per frasa → cover senyum ekor → audit.
- Skrip `scripts/cek_narasi.py` teruji pada contoh kertas
  `references/contoh-kertas-narasi.md` (struktur + dialog utuh).
- Total 36 skill.

## 2026.12.31 — bengkel_episode_style aturan final
- Tema khas background wajib menggambarkan logo/jenis yang dibahas
  (gear Sculta, filmstrip rea-video, gutter log Winc, binary+PDF Weavon).
- Persentase kinetik besar bergerak + suara interaktif tick/ding/pop.
- Tidak ada teks keluar kotak chip/form/kartu/pill/tabel; wrap/shrink/clip,
  bukti crop zoom frame asli semua beat.
- Cover senyum mata terbuka di belakang/ekor, baju pembuka = penutup =
  cover sama persis, tanpa watermark teks.
- Lips onset kata master, suara normal tanpa atempo/pitch, isi tanpa
  karakter, jadwal YouTube 14.30 / IG 19.30 WIB terjadwal langsung posting.
- Total tetap 35 skill.

## 2026.12.30 — skill joglo_combo + push 35
- +1 skill orisinal `joglo_combo`: scene joglo 100% render-by-code, tangga
  kumulatif 8 step + combo 7 trik kota, satu scene kamera terkunci,
  geometri sama antar tahap, label pengganti jujur. Skrip PIL+ffmpeg
  `scripts/joglo_combo.py` teruji render sampel 360x640 4 detik 96 frame.
- Total 35 skill.

## 2026.12.30 — skill style episode Bengkel + push 34
- Perkeras bengkel_episode_style: band highlight atas kartu dilarang
  (terbaca kampul keluar kotak), shine diagonal inset >=12px saja,
  bukti crop zoom sudut kartu.
- Perbaikan bengkel_episode_style: highlight/shine liquid glass wajib
  ter-clip border radius kartu, keluar kotak/dobel tepi = gagal audit.
- Tema baru bengkel_episode_style: D Aurora (malam biru-hijau-ungu,
  glass gelap) + E Pearl (mutiara terang, glass terang), palet hex
  usulan belum teruji render, aturan kontras/ASLI/anti-flat.
- +1 skill orisinal `bengkel_episode_style`: style episode vertikal
  Bengkel Repo & Rust acuan Weavon v8 (tema liquid glass A Peach/
  B Sage Mint/C Lavender, presenter full body matte hanya saat lips
  pas, teks kinetic bilingual, kata pemicu, sound pass, cover ekor
  1 detik, kartu 90/920, audit 5 menit) + contact frame v8 SVG 136 KB.
- Sync pembaruan dynamic_presenter_reel, phone_first_web_ui_check,
  social_publishing_package_check dari workspace.
- Total 34 skill.

## 2026.12.29 — skill zona layar + push 33
- +1 skill orisinal `safe_zone_overlay`: zona aman 9:16 Reels/Shorts/TikTok,
  tabel 1080x1920 (inti gabungan x120-888 y288-1248, band praktis x60-920
  y180-1560), skrip overlay grid PIL teruji di cover rea-video v5.
- Total 33 skill (32 sebelumnya kini ikut ter-push).

## 2026.12.28 — tambahan dari bedah daftar Musthzen
- Bedah 330 skill Musthzen: 315 belum diuji, 13 teruji/terbukti, 2 gagal;
  ceklist bukti lengkap di EVIDENCE-CHECKLIST.md.
- +3 skill orisinal teruji: `sample_first_video_production` (terbukti
  dipakai), `ffmpeg_finishing` (uji ulang potong+loudnorm -13,99 LUFS),
  `skill_evidence_checklist` (script penghitung status bukti).
- Skill teruji Musthzen lain (autoclip, real-sfx, openverse, dll) belum
  disalin: menunggu file+asal+lisensi, audit, dan uji sampel sendiri.
- Total 32 skill.

## 2026.12.28 — rilis pertama
- 29 skill terkurasi: video render-by-code (diorama, bedah, style packs, framework),
  produksi Flow/prompt, konten & riset, audio/3D, dan meta-skill Muse
  (doctor, skill manager, skill scout, active learning).
- Installer `install.sh` dengan backup otomatis, `sync-from-workspace.sh`
  untuk update berkala, katalog mesin `catalog.json`.
- Batas jujur: skill wrapper tidak menyertakan engine upstream;
  status uji tiap skill tertulis di SKILL.md masing-masing.
