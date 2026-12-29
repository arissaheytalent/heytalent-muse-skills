# FFmpeg Finishing

Skill orisinal HeyTalent. Status bukti: TERBUKTI — uji potong+loudnorm
lulus 2026-12-26 dan dipakai produksi (audit Musthzen 2026-12-28);
diuji ulang di mesin pengelola 2026-12-28 (lihat EVIDENCE-CHECKLIST.md).

## Pakai untuk
Potong/gabung klip, resize/crop vertikal 1080x1920, ekstrak/ganti audio,
normalisasi loudness, buat pratinjau kecil, contact sheet frame.

## Aturan
1. ffprobe dulu: durasi, resolusi, fps, codec, stream audio. Jangan tebak.
2. Jangan timpa file sumber; keluaran nama baru.
3. Loudness target -14 LUFS, true peak <=-1 dBTP. Ukur dengan
   `ffmpeg -i in.mp4 -af loudnorm=print_format=json -f null -`,
   lalu terapkan loudnorm terukur (dua pass) bila perlu.
4. Musik/SFX di bawah suara narasi; rasa akhir dinilai telinga pemilik akun,
   angka loudness hanya QA lapis kedua.
5. Verifikasi keluaran: ffprobe ulang + frame sampel + durasi cocok.
   Sebut angka hasil ukur, bukan klaim "sudah bagus".
6. Pratinjau kecil dulu untuk persetujuan, versi HD menyusul.
