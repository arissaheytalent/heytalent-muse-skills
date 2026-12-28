# YouTube Agent Skill

Sebelas mode menulis dan menganalisis untuk menjalankan channel YouTube Bengkel Repo & Rust: naskah hook, paket judul-thumbnail, edit, komentar, rencana mingguan, riset viral, retensi, Shorts, SEO, chapter, dan audit channel. Wrapper baca-saja; tidak mempublikasikan sendiri.

Wrapper lokal untuk paket upstream `youtube-agent-skill` dari
<https://github.com/Jakeschincariol/youtube-agent-skill> (MIT). Checkout-nya ada di
`vendor/youtube-agent-skill`. pemilik akun/Arissa menyetujui pemasangan
**wrapper saja** pada 22 Desember 2026 setelah diberi tahu repo ini gagal cek
risiko eksekusi.

## Cara memakai upstream

- Sebelum memakai salah satu mode di bawah, baca berkas upstream-nya secara
  penuh sebagai teks di `vendor/youtube-agent-skill/skills/yt-*/SKILL.md`,
  lalu adaptasikan ke konteks Bengkel Repo & Rust. Jangan menyalin mentah
  contoh, formula, atau kalimat dari kreator lain.
- Talent channel adalah Arissa. Suaranya natural bahasa Indonesia seperti
  manusia, caption bilingual Indonesia + Inggris, teks Inggris besar model
  kinetic, dan setiap klaim dibayar bukti uji sendiri. Sertakan info repo
  (tautan repo, skill, dan jalur yang benar-benar dipakai) supaya penonton
  pulang membawa sesuatu, dan siapkan komentar sematan berisi info repo itu
  untuk di-pin setelah tayang.
- Angka yang disebut hanya angka terverifikasi. Bila data yang dibutuhkan
  skill tidak ada, minta datanya atau tulis tanpa angka itu; jangan
  mengarang star, views, retensi, atau benchmark.

## Sebelas skill upstream

| Mode | Gunanya | Pemakaian di Bengkel Repo & Rust |
| --- | --- | --- |
| `yt-script` | Satu ide jadi naskah: lima hook dari 21 formula, dinilai, lalu naskah lisan dengan beat retensi ditandai | Naskah episode top repo mingguan, pendatang baru, repo Rust, dan skill up kreator; hook pembuka memperlihatkan Arissa dan langsung ke rasa penasaran |
| `yt-package` | Judul dan thumbnail sebagai satu pasangan, diperiksa dari pemotongan di HP, pengulangan kata, dan kekaburan | Paket judul bilingual + cover gaya A dinilai sebagai satu permukaan klik, bukan dua pekerjaan terpisah |
| `yt-edit` | Transkrip rekaman jadi daftar keputusan edit: jeda mati, filler, retake, lengkap dengan timecode | Merapikan rekaman/voice over episode sebelum dibungkus; daftar potongnya diterapkan manual oleh kita |
| `yt-comment` | Komentar dipilah ke tumpukan prioritas, draf balasan dengan suara kreator, dan saran mana yang di-pin | Memilah komentar penonton bengkel dan menyiapkan draf balasan; komentar info repo jadi kandidat pin |
| `yt-plan` | Rencana seminggu yang muat di jam yang benar-benar tersedia: satu jangkar, satu yang murah, tiga Shorts | Kalender bengkel: top repo tiap minggu sebagai jangkar, pendatang baru dan skill up kreator sebagai pengisi |
| `yt-viral` | Mencari yang sedang jalan di niche, diperingkat dari kelipatan terhadap median channel-nya sendiri, bukan ukuran channel | Radar repo/Rust/AI yang meledak melebihi ukuran channel pembahasnya, untuk bahan ATM yang orisinal |
| `yt-retention` | Membaca ekspor retensi YouTube Studio: kebocoran hook, tebing, dan geseran turun, lalu apa yang diubah | Setelah episode tayang dan data Studio tersedia, cari detik penonton pergi dan hubungkan dengan yang sedang dikatakan |
| `yt-shorts` | Mencari Shorts yang tersembunyi di video panjang, dengan kalimat pembuka baru untuk tiap potongan | Memotong episode panjang bengkel jadi Shorts yang berdiri sendiri, bukan sekadar klip momen terbaik |
| `yt-seo` | Deskripsi, tag yang layak dipasang, dan tiga kueri pencarian yang harus dimenangkan | Deskripsi bilingual berisi tautan repo dan kata kunci yang benar-benar diketik orang; ingat tag pengaruhnya kecil |
| `yt-chapters` | Chapter dari transkrip, divalidasi terhadap aturan YouTube agar benar-benar tampil | Chapter untuk video panjang bengkel, misalnya per repo yang dibongkar |
| `yt-audit` | Audit channel menyeluruh yang berakhir pada SATU perbaikan, bukan dua puluh | Audit berkala Bengkel Repo & Rust: kemasan, konsistensi, 15 detik pertama, lalu satu perbaikan terpenting |

## Batas keras

- **Repo upstream gagal cek risiko eksekusi.** Karena itu pemasangan ini
  wrapper saja: hanya membaca teks README dan berkas `SKILL.md` upstream.
  Enam tool Python upstream (penilai hook, pemeriksa judul, pendeteksi jeda
  mati, pembuat chapter, pembaca retensi, dan pemeringkat outlier) **tidak
  dijalankan** tanpa persetujuan terpisah dari pemilik akun untuk momen itu.
- Jangan jalankan install script upstream, jangan menyalin folder `yt-*` ke
  konfigurasi agent/IDE mana pun, jangan mengubah konfigurasi shell/IDE, dan
  jangan menambahkan API key. Paket ini memang tidak butuh API key.
- Skill ini **menulis dan menganalisis saja, tidak mempublikasikan sendiri**.
  Unggahan video, komentar, pin, dan balasan komentar tetap hanya dilakukan
  setelah pemilik akun menyetujui teks dan media finalnya; draf balasan tidak pernah
  terkirim sendiri.
- Skor hook upstream adalah **heuristik, bukan prediksi viral**. Panelnya
  dikalibrasi terhadap 74 hook pendek nyata dan menurut upstream sendiri
  nyaris tidak bisa membedakan hit dan miss dari kreator yang sama. Skor
  rendah alasan untuk menengok lagi; skor tinggi bukan janji. Selama tool-nya
  belum dijalankan, penilaian hook yang kita buat adalah penilaian manual dan
  harus disebut begitu, bukan angka keluaran tool.
- Klasifikasi formula di `yt-viral` adalah penilaian tentang kata-kata judul
  yang terlihat, bukan bukti penyebab views-nya. Mode itu membaca daftar
  publik saja; tidak login sebagai siapa pun dan tidak menyentuh kredensial.
- Status jujur saat ini: wrapper terpasang dan checkout upstream ada, tetapi
  tool Python-nya belum pernah dijalankan atau teruji di sini. Di konten,
  skill ini hanya boleh disebut baru terpasang sebagai wrapper sampai
  benar-benar kepakai dalam produksi episode.

## Websites

- [youtube-agent-skill on GitHub](https://github.com/Jakeschincariol/youtube-agent-skill)
  untuk paket upstream sebelas skill dan README-nya.
