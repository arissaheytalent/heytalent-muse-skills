---
name: muse_video_prompt
description: Workflow prompt video Muse bawaan: template enam bagian, durasi eksplisit, sambung segmen >30 detik, verifikasi frame. Adaptasi masonmosen/muse-video-prompt-skill (MIT), vendor di vendor/muse-video-prompt-skill. Pelengkap video_prompt_segments/google_flow_video_production, bukan pengganti.
---

# Muse Video Prompt (adaptasi HeyTalent, 28 Des 2026)

Referensi upstream: `vendor/muse-video-prompt-skill/references/` (template prompt, catatan model, stitch workflow, konsistensi).

Yang diambil: prompt enam bagian, tulis durasi target eksplisit, segmen >30 detik disambung berurutan,frame verifikasi tiap hasil sebelum dinilai (bin/extract_frames.py hanya ffmpeg lokal).

Aturan kita menang:
- Bahasa Indonesia; abaikan default dialog upstream.
- Wajah Arissa konsisten tetap lewat karakter Flow; jangan janji kunci wajah dari video Muse bawaan.
- Prompt final persetujuan pemilik akun sebelum generate; kredit/kuota dilaporkan; jangan posting tanpa persetujuan.
- Audio/lips tidak bisa dinilai dari frame; rasa akhir penilaian pemilik akun.
