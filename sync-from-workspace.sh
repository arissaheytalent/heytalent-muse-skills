#!/usr/bin/env bash
# Pengelola: sinkronkan skill terkurasi dari workspace lokal ke repo ini.
# Daftar skill = folder yang sudah ada di skills/ (tambah skill baru = buat foldernya dulu, uji, baru sync).
set -euo pipefail
cd "$(dirname "$0")"
SRC="${MUSE_SKILLS_SRC:-$HOME/workspace/custom-skills}"
python3 - "$SRC" <<'PY'
import pathlib, re, json, sys, datetime
src=pathlib.Path(sys.argv[1]); dst=pathlib.Path("skills")
catalog=[]
for d in sorted(p for p in dst.iterdir() if p.is_dir()):
    s=d.name
    for f in (src/s).iterdir():
        if f.is_file() and f.name!=".write-lock" and f.suffix in (".md",".yaml",".yml",".py",".sh",".json"):
            t=f.read_text(errors="ignore")
            t=re.sub(r"jangan posting tanpa persetujuan Hans; watermark sesuai brand tujuan \([^)]*\)[^;]*;",
                     "jangan posting tanpa persetujuan pemilik akun; watermark sesuai brand tujuan;", t)
            t=t.replace("suara final Arissa = Rissa, bukan TTS bawaan;","suara final mengikuti pemilik akun, bukan TTS bawaan;")
            t=t.replace("~/workspace/vendor/","vendor/").replace("Hans","pemilik akun")
            (d/f.name).write_text(t)
    sk=(d/"SKILL.md").read_text(errors="ignore") if (d/"SKILL.md").exists() else ""
    m=re.search(r"description:\s*>?\s*\n?\s*(.+)",sk)
    catalog.append({"name":s,"description":(m.group(1).strip()[:220] if m else ""),"files":sorted(p.name for p in d.iterdir())})
ver=datetime.date.today().strftime("%Y.%m.%d")
pathlib.Path("catalog.json").write_text(json.dumps({"version":ver,"skills":catalog},indent=2,ensure_ascii=False)+"\n")
print(f"{len(catalog)} skill tersinkron, versi {ver}. Periksa git diff, perbarui CHANGELOG, lalu commit.")
PY
