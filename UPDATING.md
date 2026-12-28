# Alur update berkala

Pengelola repo (Rissa/Hans) memperbarui repo ini setiap ada skill baru yang lolos uji
atau perbaikan berarti pada skill yang sudah ada — target ritme mingguan, bukan borongan.

1. Skill baru diuji dulu di workspace (render/tes nyata, bukan cuma terpasang).
2. Buat folder `skills/<nama>/` kosong, lalu jalankan `./sync-from-workspace.sh`.
3. Periksa `git diff`: tidak ada secret/token/cookie/data pribadi; jalankan muse_doctor.
4. Naikkan versi tanggal di `catalog.json` (otomatis dari sync) dan README,
   tambah entri `CHANGELOG.md` (baru / berubah / batas jujur).
5. Commit dengan pesan `skills: <ringkasan> (YYYY.MM.DD)`, push.
6. Rekan tim update dengan `git pull && ./install.sh`.

Skill yang belum teruji, lisensinya belum aman, atau khusus akun pribadi
tidak masuk repo ini sampai statusnya jelas.
