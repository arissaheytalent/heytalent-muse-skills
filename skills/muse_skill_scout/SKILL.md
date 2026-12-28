---
name: muse_skill_scout
description: Cari repo skill Muse yang direkomendasikan orang, saring engagement/lisensi/red-flag, laporan saja tanpa install otomatis. Adaptasi HUANG-J-J/muse-skill-scout (MIT), vendor di vendor/muse-skill-scout.
---

# Muse Skill Scout (adaptasi HeyTalent, 28 Des 2026)

Pakai saat pemilik akun minta skill Muse yang lagi direkomendasikan/trending. Hasilnya laporan kandidat; install hanya repo spesifik yang pemilik akun setujui sesudah audit kita.

Jalur yang diizinkan di sini hanya yang gratis tanpa akun: temukan URL postingan lewat pencarian web kita, lalu verifikasi:

```bash
cd ~/workspace && python3 vendor/muse-skill-scout/scout.py --post <URL> --out /tmp/scout-report --state /tmp/scout-state.json
```

Aturan kita menang (lebih ketat dari upstream):
- Dilarang sumber cookie/akun burner X dan sumber berbayar (X API/xAI) tanpa keputusan eksplisit pemilik akun; jangan pernah minta cookie/token lewat chat.
- Repo kandidat tetap diaudit manual (lisensi, script, pola secret/remote-exec) sebelum diusulkan install.
- Sebut sumber yang gagal/tidak tersedia apa adanya di laporan.
