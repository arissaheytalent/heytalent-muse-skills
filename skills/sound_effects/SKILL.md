# Sound Effects

Sound pass terukur untuk video motion-graphics: daftar cue dari timeline
komposisi, cek beat grid musik lawan kick, potongan mendarat di beat,
satu SFX rekaman asli per cue dari pustaka bawaan CC0, mix sekitar
−16 LUFS true peak di bawah −4 dBFS diukur di MP4 hasil ekspor, dibuktikan
dengan frame/waveform per cue dan 5 timestamp buat dicek manusia pakai
headphone. Wrapper lokal baca-saja untuk repo upstream; mekanismenya
dipelajari dan di-ATM orisinal dengan alat kita sendiri.

Wrapper lokal untuk skill `sound-effects` dari repo upstream
<https://github.com/Barty-Bart/motion-graphics> (pasangan motion-broll,
repo yang sama; lisensi kode MIT, SFX bawaan CC0 1.0 — terverifikasi
dari `LICENSE`, `README.md`, dan `skills/sound-effects/LICENSES.md`
upstream pada 24 Desember 2026). Checkout baca-saja (shallow) ada di
`vendor/motion-graphics`, skill-nya di
`skills/sound-effects/` (SKILL.md, README.md, LICENSES.md, MUSIC.md,
TOP-PICKS.md, `scripts/sound_pass.py`, `scripts/report.py`, dan `sfx/`
berisi 109 file .ogg CC0 per kategori: whoosh, click, pop, riser,
impact, tick, typing, ding, glitch, transition, ui-blip, ambience,
kit). Metode sound-pass-nya dikreditkan upstream ke Vox (@Voxyz_ai).
pemilik akun memilih "Pasang motion-broll + sound-effects wrapper aja" pada
24 Desember 2026 setelah bedah lima skill reel anwarhidayat.id di
`workspace/bengkel-repo-rust/bedah-5-skill-anwarhidayat.md`.

## Cara pakai upstream (di mesin pemiliknya)

Prinsipnya: agent tidak bisa mendengar, jadi semua diukur dan tidak
pernah diklaim "kedengaran enak" — manusia yang cek 5 timestamp
paling berisiko pakai headphone.

1. **Cek lisensi dulu, tiap video, sebelum ekspor final.** Tentukan use
   case (YouTube/IG/TikTok/iklan/klien/dll), buka halaman lisensi
   terkini tiap sumber yang benar-benar dipakai, laporkan apa adanya.
   Yang dihitung aman upstream hanya CC0 dan Mixkit Free License.
   SFX bawaan repo semuanya CC0 (Kenney + Freesound CC0, diverifikasi
   per suara upstream 12 Oktober 2026, dipangkas/dinormalisasi jadi
   OGG). Suara/musik Mixkit **diunduh saat runtime ke folder proyek,
   tidak pernah disimpan di repo skill dan tidak boleh
   didistribusikan ulang** sebagai file/tool/template. Lisensi musik
   yang tidak terkonfirmasi ditandai apa adanya, tidak disebut aman.
2. Setup: ffmpeg + Python 3.10+, venv khusus berisi librosa,
   soundfile, numpy, scipy, matplotlib.
3. **Daftar cue** dari sumber komposisi (timeline HyperFrames/Remotion,
   label GSAP, `plan.json` motion-broll) atau deteksi potongan scene.
   Tipe cue dipetakan ke kategori: movement/scene_cut → whoosh (mulai
   2 frame lebih awal), appear/success → pop pas frame, click → click,
   typing → typing pelan sepanjang durasi, build_up → riser yang
   **berakhir** di hit berikutnya, reveal → impact paling keras,
   hover/UI kecil → tick sangat pelan, bed → ambience. Satu suara per
   cue, variasikan take dalam kategori yang sama biar tidak robotik.
   Kit bawaan (`sfx/manifest.json` → `default_kit`) dipakai dulu:
   whoosh/click/pop/riser/impact/tick CC0, typing Mixkit runtime.
4. **Beat grid dicek, bukan dipercaya:** librosa beat_track bisa
   mengunci off-beat, jadi musik di-low-pass di bawah 120 Hz dan kick
   dibandingkan ke garis beat 4 bar pertama; geser grid sebesar offset
   median bila perlu, tunjukkan plotnya.
5. Gerakan besar (hard cut, reveal) ditaruh di beat: geser timing
   animasi bila bisa, kalau tidak geser titik mulai musik; laporkan
   error per potongan dalam ms.
6. **Mix:** prioritas voiceover > SFX > musik; bed musik ±12 dB di
   bawah SFX dan ducking 8–12 dB di bawah voiceover. Target ±−16 LUFS
   integrated, true peak di bawah −4 dBFS, **diukur di MP4 hasil
   ekspor, bukan WAV antara**, termasuk cek mono buat speaker HP.
   Ekspor → ukur → atur gain/limiter → ekspor dan ukur lagi.
7. **Bukti:** frame sebelum/sesudah tiap cue + plot waveform
   (`checks/cue-XX.png`), laporan HTML berisi cue, suara yang dipakai
   dengan tombol play, sumber, lisensi, kredit, dan alternatif per
   kategori buat dipilih manusia (`swaps.json`), `SOUND.md`,
   `CREDITS.txt` siap tempel deskripsi (CC0 tidak wajib kredit, tapi
   jadi bukti sumber bila platform menandai audio), dan 5 timestamp
   paling berisiko buat dicek headphone.

Aturan keras upstream: **jangan sintesis musik/SFX pakai kode** (beep
oscillator), pakai file rekaman asli; pustaka bawaan dulu sebelum
sumber runtime; hanya CC0 yang boleh masuk folder `sfx/` repo.

## Cara kita memakainya (ATM orisinal)

- Penguat rasa hidup pasangan motion-broll: tiap morph, kartu
  meluncur, centang, badge, dan kapsul CTA di episode Arissa/Musthzen
  dapat **satu SFX per cue gerakan**, dipilih per fungsi, sangat pelan
  di bawah suara — musik santuy kita tetap di bawah voice over, SFX
  tidak menutup kata. Ini menggantikan pop buatan sendiri yang
  sekarang kita pakai.
- Ambil disiplin ukurnya ke SOP bengkel: daftar cue dari beat yang
  sudah kita petakan per kata, ukur loudness/true peak di file final
  (bukan antara), cek mono HP, dan serahkan beberapa timestamp buat
  pemilik akun dengar sendiri sebelum tayang. Jangan pernah mengklaim audio
  "sudah enak" dari angka saja.
- Buat Musthzen: whoosh/pop/tick lembut per elemen melayang di panggung
  krem, impact hanya di payoff, riser berakhir di reveal — simpel,
  tidak ramai, sesuai gaya santainya.
- Bank CC0-nya aman monetisasi dan boleh dipakai ulang; kredit tetap
  dicatat per episode sebagai bukti sumber. Suara Mixkit runtime hanya
  bila benar-benar perlu dan lisensinya dicek hari itu juga; jangan
  simpan file Mixkit di repo/workspace skill kita.
- Earshot kita tetap wrapper belum teruji; skill ini jalur SFX
  rekaman terukur yang lebih konkret. Keduanya jangan dicampur
  klaimnya di konten.

## Batas keras

- **Wrapper saja.** Checkout upstream gagal cek risiko eksekusi sistem
  saat di-clone 24 Desember 2026 (seperti skill wrapper kita
  sebelumnya). Catatan audit direktori yang disebut bedah — peringatan
  pola `eval` di metadata video — terkonfirmasi sebatas teks: kata
  `eval` muncul satu kali di `skills/sound-effects/scripts/sound_pass.py`
  (dan satu kali di SKILL.md skill object-separation, bukan skill ini).
  Karena itu script upstream (`scripts/sound_pass.py`,
  `scripts/report.py`) **tidak dijalankan**, venv librosa/soundfile/
  numpy/scipy/matplotlib **tidak disetup**, tidak ada package
  di-install, tidak ada suara Mixkit diunduh, konfigurasi shell/IDE
  tidak diubah, dan tidak ada API key ditambahkan. Menjalankan
  upstream perlu persetujuan terpisah pemilik akun setelah script-nya direview
  dan rencana setup/ukuran download-nya jelas.
- Lisensi: kode MIT, SFX bawaan CC0 1.0 (boleh dipakai, diubah,
  didistribusikan, termasuk video monetisasi), metode dikreditkan ke
  Vox. Tetap cek lisensi sumber yang benar-benar dipakai pada hari
  produksi, sesuai aturan upstream sendiri; sumber bisa mengubah
  ketentuannya.
- Status jujur: **baru terpasang sebagai wrapper, belum kepakai dan
  belum teruji.** Bank SFX CC0 dan pipeline cue→mix→laporan upstream
  belum pernah dijalankan di sini; SFX kita sekarang masih pop pelan
  buatan sendiri. Di konten, skill ini hanya boleh disebut baru
  terpasang sebagai wrapper.

## Websites

- [motion-graphics on GitHub](https://github.com/Barty-Bart/motion-graphics)
  untuk repo upstream 6 skill dan README-nya.
