# Skill Evidence Checklist

Skill orisinal HeyTalent. Status bukti: TERUJI 2026-12-28 — script
`check_evidence.py` dijalankan pada daftar 330 skill Musthzen dan
menghasilkan hitungan yang cocok dengan hitungan manual
(lihat EVIDENCE-CHECKLIST.md di repo).

## Cara pakai
`python3 check_evidence.py <daftar-skill.md>` — daftar format tabel
markdown `| \`nama\` | fungsi | sumber | status |`.
Keluaran: total, hitungan per status, daftar yang bukan BELUM DIUJI.

## Tingkat bukti, jangan dicampur
- TERBUKTI DIPAKAI: ada karya tayang/produksi yang memakainya.
- TERUJI: ada tes render/run terukur, belum produksi.
- TERBUKTI SEBAGIAN: sebagian jalur jalan, sebut yang belum.
- DIUJI GAGAL: pernah dicoba dan gagal, catat sebabnya.
- BELUM DIUJI: terpasang saja. Bukan berarti tidak berguna, tapi
  tidak boleh diklaim bisa dan tidak boleh masuk repo sebagai teruji.

## Gerbang masuk repo HeyTalent
1. File skill + asal + lisensi jelas (bukan cuma nama di daftar orang).
2. Audit keamanan (muse_doctor): tanpa secret/cookie/remote-exec.
3. Uji sampel terkecil yang bisa gagal di mesin sendiri, angka dicatat.
4. Tidak duplikat klaster yang sudah ada; satu tahap satu skill utama.
5. Lolos semua baru ditambah, dengan atribusi dan status bukti jujur.
