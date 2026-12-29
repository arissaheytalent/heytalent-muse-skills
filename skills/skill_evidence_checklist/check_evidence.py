#!/usr/bin/env python3
"""Hitung status bukti dari daftar skill tabel markdown. Read-only."""
import re, sys, collections, pathlib
p = pathlib.Path(sys.argv[1])
rows, cat = [], ""
for line in p.read_text(errors="ignore").splitlines():
    if line.startswith("## ") and "(" in line:
        cat = line[3:].strip()
    m = re.match(r"\| `([^`]+)`[^|]*\| [^|]* \| [^|]* \| ([^|]*) \|", line)
    if m:
        rows.append((cat, m.group(1).strip(), m.group(2).strip()))
print(f"total {len(rows)}")
for k, v in collections.Counter(r[2].split(" \u2014")[0].split(" menurut")[0] for r in rows).most_common():
    print(f"{v}\t{k}")
print("-- bukan BELUM DIUJI --")
for r in rows:
    if "BELUM" not in r[2]:
        print(f"{r[1]}\t{r[2]}")
