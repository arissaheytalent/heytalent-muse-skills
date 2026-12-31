# HeyTalent Muse Skills

Repo khusus skill Muse yang dikurasi dan diuji tim HeyTalent, diperbarui berkala.
Tujuannya satu: rekan satu tim tinggal clone, pasang, dan langsung pakai skill yang sama —
tanpa mondar-mandir kirim file dan tanpa menebak mana yang sudah terbukti jalan.

Versi: **2026.12.31** · 36 skill · lihat [catalog.json](catalog.json) dan [CHANGELOG.md](CHANGELOG.md)

## Cara pasang (untuk rekan tim)

```sh
git clone <url-repo-ini> heytalent-muse-skills
cd heytalent-muse-skills
./install.sh            # pasang semua skill ke ~/workspace/custom-skills/
./install.sh diorama_video bedah_video   # atau pasang pilihan saja
```

Installer tidak menimpa diam-diam: skill yang sudah ada di tujuan dicadangkan dulu
ke `~/workspace/custom-skills/.backup-<tanggal>/` sebelum diganti.

## Cara update

```sh
cd heytalent-muse-skills
git pull
./install.sh
```

## Isi repo

| Kelompok | Skill |
|---|---|
| Video render-by-code | `diorama_video`, `bedah_video`, `animation_style_packs` (/kolase /bongkar /gamejadul /simrumah), `framework_picker`, `dynamic_presenter_reel`, `hyperframes`, `remotion`, `motion_broll`, `sound_effects`, `emil_animation`, `sample_first_video_production`, `ffmpeg_finishing`, `safe_zone_overlay`, `bengkel_episode_style`, `joglo_combo`, `narasi_niche_master_lips` |
| Produksi AI video | `google_flow_video_production`, `video_prompt_segments`, `muse_video_prompt`, `awesome_muse_prompts` |
| Konten & riset | `creator_trend_research`, `last30days`, `youtube_agent_skill`, `social_publishing_package_check`, `humanizer`, `stop-slop` |
| Audio & 3D | `earshot`, `sculta`, `free_gpu_model_test` |
| Meta-skill Muse | `muse_doctor`, `muse_skill_manager`, `muse_skill_scout`, `muse_active_learning`, `ponytail`, `phone_first_web_ui_check`, `skill_evidence_checklist` |

## Aturan main

1. **Uji dulu, baru ngomong.** Skill di repo ini sudah dipasang dan diuji jalurnya;
   tetap sebut jujur mana yang sudah kepakai produksi vs baru teruji render/tes.
2. **Jangan posting tanpa persetujuan** pemilik akun atas teks dan media final.
3. **Watermark sesuai brand tujuan**, label AI dari platform, bukan label visual di frame.
4. **Fakta/angka wajib sumber** dan hasil uji sendiri; label ASLI vs ILUSTRASI jujur.
5. Skill wrapper menunjuk ke repo upstream-nya — engine upstream tidak disertakan
   dan tidak dijalankan otomatis. Baca batas tiap skill di `SKILL.md`-nya.
6. Jangan masukkan secret, token, cookie, atau data pribadi ke repo ini.
   Jalankan `muse_doctor` sebelum push.

## Update berkala (untuk pengelola)

```sh
./sync-from-workspace.sh   # salin ulang skill terkurasi dari ~/workspace/custom-skills, sanitasi, perbarui katalog
git diff                   # periksa perubahan
# naikkan versi di catalog.json + CHANGELOG.md, lalu commit & push
```

Ceklist bukti tiap skill: [EVIDENCE-CHECKLIST.md](EVIDENCE-CHECKLIST.md).
Detail alur: [UPDATING.md](UPDATING.md). Atribusi upstream: [ATTRIBUTION.md](ATTRIBUTION.md).
