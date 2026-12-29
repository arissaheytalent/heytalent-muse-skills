# Ceklist Bukti Skill — bedah daftar Musthzen 2026-12-28

Sumber: daftar 330 skill kiriman Musthzen (nama+fungsi+status saja,
isi SKILL.md dan lisensi upstream tidak ikut). Dihitung ulang dengan
`skill_evidence_checklist/check_evidence.py` 2026-12-28, hasil cocok:
**330 total = 315 BELUM DIUJI + 13 teruji/terbukti + 2 diuji gagal.**
Kategori: Video & Animasi 103, 3D & Render 55, Meta/Otomasi 40,
Konten & Sosial 34, Bisnis 31, Gambar/Desain 25, Audio 24, Riset 18.
Klaster duplikat terukur dari awalan nama: threejs 42, hyperframes 14,
yt- 12, replica 11, gsap 8, automate 5. Masalahnya bukan kurang skill,
tapi pilihan tumpang tindih tanpa peta tahap.

## Ceklist bukti 15 yang bukan BELUM DIUJI

| Skill | Bukti (klaim daftar) | Vonis repo HeyTalent |
|---|---|---|
| bengkel_episode_style | TERBUKTI DIPAKAI, style Weavon v8 + SOP konten Bengkel, contact frame v8 diekstrak ffmpeg 2026-12-30 | ✅ DITAMBAH 2026-12-30 sebagai skill orisinal tim |
| safe_zone_overlay | TERUJI, skrip overlay grid jalan 2026-12-29 di cover rea-video v5, angka dari safe-zone tim | ✅ DITAMBAH 2026-12-29 sebagai skill orisinal tim |
| sample_first_video_production | TERBUKTI DIPAKAI, standar sampel-dulu | ✅ DITAMBAH 2026-12-28 sebagai skill orisinal tim |
| ffmpeg | TERBUKTI, potong+loudnorm lulus 2026-12-26, produksi | ✅ DITAMBAH sebagai `ffmpeg_finishing` orisinal, diuji ulang 2026-12-28: potong 3→2,0 dtk, loudness terukur -13,99 LUFS, TP -9,99 dBTP |
| hyperframes | TERBUKTI DIPAKAI di karya | Sudah ada di repo (29 awal) |
| remotion | TERBUKTI DIPAKAI template/episode | Sudah ada di repo |
| humanizer | TERBUKTI uji sampel | Sudah ada di repo |
| last30days | TERUJI audit 2026-12-26 | Sudah ada di repo |
| autoclip | TERUJI audit 2026-12-26 | ⏳ Tunggu file+asal+lisensi dari Musthzen, lalu audit+uji sampel |
| claude-ffmpeg-skill | TERUJI audit 2026-12-26 | ⏳ Duplikat tahap ffmpeg_finishing; hanya masuk bila terbukti lebih baik di sampel |
| ffmpeg-skill | TERUJI audit 2026-12-26 | ⏳ Sama, duplikat tahap finishing |
| ghost-editor | TERBUKTI SEBAGIAN, autocut jalan, render penuh belum | ⏳ Tunggu file+lisensi; status sebagian harus tertulis apa adanya |
| rea-video | TERUJI audit 2026-12-26 | ⏳ Wrapper kita ada tapi lisensi upstream belum aman; jangan masuk repo sebelum jelas |
| real-sfx | TERUJI audit 2026-12-26 | ⏳ Tunggu file+lisensi; calon pasangan sound_effects |
| openverse | TERUJI audit 2026-12-26 | ⏳ Tunggu file+lisensi; aset CC + ledger berguna buat provenance |
| claude-video-effects | DIUJI GAGAL, butuh cv2 | ❌ Tidak ditambah; wrapper lama lisensi belum aman |
| earshot | DIUJI GAGAL di mesin Musthzen, perintah tidak ada | Sudah ada di repo dari jalur kita (teruji offline di sini); di mesin Musthzen perlu install ulang, bukan bukti gagal skill-nya |

Ditambah juga `skill_evidence_checklist` (orisinal, TERUJI 2026-12-28:
script-nya menghitung daftar ini persis 330/315/13/2) supaya ceklist
ini bisa diulang tiap daftar baru datang. Repo jadi **32 skill**.

## Kandidat berguna dari 315 BELUM DIUJI — antre uji, BUKAN teruji
Tier S: hyperframes-motion-doctrine (satu kamera nyambung),
threejs-world-generation (dunia 3D deterministik), quality-check
(gerbang QC), hyperframes-seam-craft + cut-the-curve (sambungan),
canvas-procedural-animation (anti-diam), object-separation SAM 2 lokal.
Tier A: capture-broll/playwright-recording, video-understand,
media-use, visual-style, yt-retention + yt-viral, rig karakter 2D,
chart-animation, skill-router + skill-audit, mobile-native/break-ui.
Syarat masuk: Musthzen kirim file 6 Tier S + asal/lisensi → muse_doctor
→ uji sampel 10 detik beat Medan satu-satu → lolos uji mute+hapus teks
baru masuk repo versi berikutnya. Gagal dicatat, tidak dipasang.

## Abaikan dulu
Generator AI berbayar/API key, automate-*/scheduler (risiko
mass-produced), provider-refresh bertanggal, template-cloner
(risiko hak cipta), 42 threejs cukup subset tahap dunia/kamera/cahaya.

## Aturan pakai ceklist ini
Terpasang ≠ dikuasai. Satu tahap satu skill utama. Status naik hanya
karena bukti baru terukur. Skill baru masuk hanya bila ada tahap kosong
dan langsung diuji di karya berikutnya.
