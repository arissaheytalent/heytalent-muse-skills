---
name: muse_doctor
description: Audit kesehatan workspace/skill Muse sebelum dibagikan: deteksi pola secret, instruksi remote-exec berbahaya, skill rusak, konteks membengkak. Read-only, stdlib Python. Adaptasi rinke-zk/muse-doctor (MIT), vendor di vendor/muse-doctor.
---

# Muse Doctor (adaptasi HeyTalent, 28 Des 2026)

Pakai sebelum membagikan skill/workspace ke Novi/Musthzen/tim atau sesudah memasang skill dari repo luar.

```bash
python3 vendor/muse-doctor/muse_doctor.py <folder>
```

Aturan kita menang:
- Read-only: jangan perbaiki/hapus apa pun otomatis; laporkan temuan ke pemilik akun, perbaikan atas persetujuannya.
- Jangan tampilkan nilai secret yang terdeteksi (cukup jenis + file:baris tersamar dari keluaran alat).
- Jangan pindai folder kredensial/vault; pindai hanya folder skill/workspace yang mau dibagikan.
- Temuan pola bukan bukti kebocoran; verifikasi manual sebelum menyimpulkan.
