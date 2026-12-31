#!/usr/bin/env python3
"""Cek kertas narasi: struktur wajib + dialog master utuh.

Pakai: cek_narasi.py naskah.md ["dialog pembuka persis" "dialog penutup persis"]
Keluar 0 bila semua ada dan urut Hook<Bukti<Isi<Batas<Payoff<CTA.
"""
import sys, pathlib, re

WAJIB = ["Hook", "Bukti", "Isi", "Batas", "Payoff", "CTA"]

def main():
    if len(sys.argv) < 2:
        print(__doc__); return 2
    teks = pathlib.Path(sys.argv[1]).read_text(errors="ignore")
    gagal = []
    posisi = []
    for kata in WAJIB:
        m = re.search(rf"^\|\s*{kata}\b|^#+\s.*\b{kata}\b|^\d+\.\s+\*\*{kata}\b", teks, re.I | re.M)
        if not m:
            gagal.append(f"bagian {kata} tidak ada")
        else:
            posisi.append(m.start())
    if len(posisi) == len(WAJIB) and posisi != sorted(posisi):
        gagal.append("urutan bagian salah, wajib Hook<Bukti<Isi<Batas<Payoff<CTA")
    if not re.search(r"\d", teks):
        gagal.append("tidak ada angka bukti di naskah")
    for dialog in sys.argv[2:]:
        if dialog not in teks:
            gagal.append(f"dialog master tidak utuh persis: {dialog!r}")
    if gagal:
        print("GAGAL:"); [print("-", g) for g in gagal]; return 1
    print("LOLOS struktur narasi + dialog master utuh (rasa tetap dinilai manusia)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
