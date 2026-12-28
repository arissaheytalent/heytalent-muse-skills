---
name: muse_skill_manager
description: Inventaris skill terpasang (sistem + custom), deteksi duplikat/konflik/skill menganggur, panel kesehatan. Read-only. Adaptasi zhenbai123/muse-skill-manager (MIT), vendor di vendor/muse-skill-manager.
---

# Muse Skill Manager (adaptasi HeyTalent, 28 Des 2026)

Pakai saat pemilik akun bertanya skill apa saja yang terpasang, mana yang dobel/menganggur, atau sebelum bersih-bersih skill.

```bash
python3 vendor/muse-skill-manager/scripts/inventory.py --json /tmp/inventory.json --md /tmp/inventory.md
```

Aturan kita menang:
- Read-only: inventaris dan pemeriksaan tidak mengubah/memindah/menghapus skill.
- Data pemakaian tidak diketahui = tulis "tidak diketahui", jangan karang frekuensi/token.
- Bersih-bersih hanya atas persetujuan pemilik akun, arsip dulu yang bisa dipulihkan, jangan hapus langsung.
- Laporan tanpa token/API key/kredensial; cukup penanda "butuh API key/berbayar" bila relevan.
