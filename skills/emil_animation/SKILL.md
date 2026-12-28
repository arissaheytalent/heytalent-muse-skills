# Emil Animation

Tiga skill animasi Emil Kowalski buat gerak yang terasa benar, bukan cuma
jalan: temukan dulu mana yang layak bergerak, bangun dengan kurva/durasi/
properti persis, lalu review dan flag yang berlebihan. Wrapper baca-saja;
baru terpasang dan teruji di satu beat nyata (lihat bawah), belum kepakai
di episode penuh.

Wrapper lokal untuk repo upstream `emilkowalski/skills`
<https://github.com/emilkowalski/skills> (MIT, Copyright 2026 Emil
Kowalski, ex-Linear & Vercel). Checkout baca-saja ada di
`vendor/emil-skills` (796 KB, 23 skill, dicek 25 Desember
2026). pemilik akun menyetujui pemasangan wrapper pada 25 Desember 2026 setelah
bedah reel @hey_detya di
`workspace/bengkel-repo-rust/bedah-reel-dfy8v2oi7b.md`.

## Audit baca-saja 25 Desember 2026

- Lisensi terverifikasi dari file `LICENSE` upstream: **MIT**. Aman
  dipakai, diubah, dibagikan dengan pemberitahuan hak cipta dipertahankan.
- Repo berisi 23 skill, semuanya berkas Markdown (SKILL.md + resep/
  standar). **Tidak ada script, binary, atau kode yang dijalankan.**
  Checkout gagal cek risiko eksekusi sistem saat clone, sama seperti
  replica-skill dan youtube-agent-skill, jadi tidak ada yang di-install:
  jangan jalankan `npx skills add`, jangan pasang plugin marketplace,
  jangan salin folder ke `~/.claude/skills/` atau konfigurasi agent/IDE,
  jangan ubah konfigurasi shell/IDE. Jalur amannya wrapper lokal ini:
  baca berkas upstream sebagai teks, adaptasikan ke konteks kita.
- Reel menyebut "cukup 3 skill"; repo aslinya 23 skill (animate-expo,
  improve-animations, remove-animations, choreograph, gestures, dll).
  Tiga yang kita pasang adalah pintu masuknya; skill lain belum diaudit
  satu-satu dan belum boleh diklaim kepakai.
- transitions.dev (bonus di reel) **bukan** bagian repo ini dan tidak
  ikut terpasang. Lisensinya bukan MIT polos (gratis komersial, tidak
  boleh redistribusi sebagai kit saingan, sebagian Pro berbayar).

## Tiga skill upstream

| Skill | Gunanya | Cara pakai di kita |
| --- | --- | --- |
| `find-animation-opportunities` | Menyapu UI mencari momen yang benar-benar untung dari gerak, menolak sisanya. Read-only, usul dengan nilai persis, tidak mengimplementasikan. Gerbangnya 4: frekuensi, tujuan, kecepatan, fungsi. | Sebelum render episode: daftar beat, tiap beat lolos gerbang atau diam. Maksimal 5–7 usul per episode, urut leverage. Beat lips dan beat yang datanya sedang dibaca penonton = tolak gerak dekoratif. |
| `animate` | Membangun satu animasi dari nol dengan urutan keputusan: layak gerak? tujuan? alat termurah? properti? kurva+durasi/spring? interupsi+keluar? reduced motion? | Bangun gerak beat baru (teks masuk, kartu glass, tombol, morph) pakai token gerak bengkel di bawah, bukan nilai karangan. |
| `review-animations` | Review gerak terhadap 10 standar non-negotiable, bias flagging, persetujuan harus diraih. Output tabel Before/After/Why + verdict Block/Approve. Dipanggil manual. | Lapis QA visual sebelum publish, sejajar checklist audit 5 menit SOP dan QA audio Earshot. Flag: ease-in, scale(0), durasi UI >300ms tanpa alasan, semua masuk sekaligus, gerak di beat yang tidak butuh. |

Urutan kerjanya berantai: **find → animate → review**. Jangan lompat
langsung animate semua elemen; itu yang bikin animasi AI terasa kaku dan
ramai sekaligus.

## Token gerak bengkel

Nilai persis dari upstream, dikunci jadi token kita supaya semua episode
terasa satu tangan. Jangan mengarang kurva yang "kelihatan familiar".

```css
--ease-out: cubic-bezier(0.23, 1, 0.32, 1);     /* masuk/keluar UI, teks, kartu */
--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1); /* gerak/morph di layar */
--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);  /* panel meluncur ala iOS */
```

| Elemen | Durasi | Catatan |
| --- | --- | --- |
| Feedback tekan tombol | 100–160ms | `scale(0.97)`, rentang halus 0,95–0,98 |
| Tooltip/popover kecil, chip | 125–200ms | |
| Dropdown, kartu, teks masuk | 150–250ms | patokan kita 220ms |
| Modal/drawer/sheet/toast | 200–500ms | pengecualian terdokumentasi |
| Morph motion-broll | penuh ±240ms sesudah kata | sudah teruji di Musthzen v8/v9, sekelas token ini |
| Stagger baris tabel/daftar | 30–80ms per baris | satu entrance per wadah, baris menyala pas kata disebut |

Aturan kerasnya:

- **Tidak pernah `ease-in` buat UI/teks masuk.** Ease-in mulai lambat,
  menunda momen yang sedang ditonton; terasa lemot. Masuk/keluar pakai
  ease-out kuat, morph di layar ease-in-out, hover/warna `ease`, gerak
  konstan (progress bar, marquee) satu-satunya yang boleh `linear`.
- **Tidak pernah `scale(0)`.** Mulai dari `scale(0.95–0.97)` + opacity 0.
  Tidak ada benda nyata yang muncul dari ketiadaan.
- **Properti hanya `transform` + `opacity`** (clip-path pengecualian
  terdokumentasi). Jangan animasikan width/height/margin/top/left.
- **Keluar lewat jalan masuknya.** Kartu masuk dari bawah, keluar ke
  bawah. Tulisan bergantian satu fokus: yang lama keluar dulu, baru yang
  baru masuk di zona yang sama.
- **Asimetris:** fase yang disengaja penonton (tekan, tahan) boleh
  lambat; respons sistem menyentak cepat.
- **Frekuensi menentukan:** yang dilihat terus-menerus (watermark, chip
  progress, HUD) jangan dianimasikan; sesekali (kartu, tabel) standar;
  langka (hook, payoff, CTA) di situlah anggaran delight — bounce kecil,
  stagger lebih royal, beat lebih panjang boleh.
- **Tujuan harus bisa dinamai:** feedback, konsistensi spasial, penanda
  state, mencegah lompatan kasar, penjelasan, delight (langka saja).
  "Kelihatan keren" bukan tujuan.
- Di web/app beneran (HeyTalent Hub): tambah `prefers-reduced-motion`
  (lebih lembut, bukan nol) dan gate hover
  `@media (hover: hover) and (pointer: fine)`. Di video reel dua hal
  itu tidak berlaku; yang berlaku token dan gerbangnya.

## Adaptasi Arissa

- Find dulu per beat sebelum render: hook dan payoff boleh wah (delight
  langka), beat tabel cukup baris menyala satu-satu stagger 30–80ms pas
  kata, beat lips jangan diganggu elemen — karakter tampil hanya saat
  lips pas, gerak di sekitarnya jangan mencuri wajah.
- Tulisan bergantian satu fokus memakai token masuk 220ms ease-out
  translate+scale, bukan fade linear 300ms generik. Kontras itu sudah
  diuji di satu beat nyata (lihat bawah).
- Review jadi QA visual resmi: sebelum publish, flag gerak >300ms tanpa
  alasan, semua-elemen-masuk-sekaligus, ease-in/linear di teks, scale(0),
  dan beat yang seharusnya diam. Sejajar checklist 5 menit dan Earshot.
- Warna khas (Sage Mint/Peach/Lavender, glass clean soft, Caveat) tetap
  identitas; token gerak ini yang bikin kekhasan itu terasa satu tangan
  di semua warna.

## Adaptasi Musthzen

- Ambil restraint-nya, bukan kepadatannya. Satu elemen melayang per
  beat sudah sejalan dengan gerbang find: sedikit, tepat, ruang kosong
  menang. Jangan ambil tempo tutorial desainer atau 43 komponen.
- Token durasi/kurva yang sama (masuk 220ms ease-out, morph ±240ms)
  supaya elemen melayang terasa satu keluarga, tapi napas beat tetap
  1,5–3,5 detik mengikuti kalimat — durasi entrance pendek, jeda antar
  beat yang panjang. Itu bukan pelanggaran token; yang diatur token
  adalah geraknya, bukan diamnya.
- Review Musthzen satu pertanyaan: "mana yang mengganggu?" Kalau ragu,
  hapus geraknya — itu remedial preference pertama upstream.

## Status jujur

- Baru terpasang **wrapper baca-saja** 25 Desember 2026, teruji di satu
  beat nyata: kontras fade linear 300ms lawan gerak bengkel 220ms
  ease-out di kartu glass catatan uji Weavon
  (`workspace/bengkel-repo-rust/emil-uji/`). Belum kepakai di episode
  penuh, belum jadi QA resmi yang jalan tiap publish.
- Di konten hanya boleh disebut: terpasang wrapper dan teruji satu beat
  dengan batas itu. Jangan klaim 23 skill kepakai, jangan pakai angka
  star upstream sebagai bukti kita, jangan janji DM link skill.
- Script upstream tidak ada dan tidak dijalankan; pemasangan plugin/
  marketplace perlu persetujuan terpisah pemilik akun.
