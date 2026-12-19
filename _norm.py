# _norm.py - regenera listas_norm/*.txt a partir de listas/*.txt
# Converte o separador final " - " (Titulo - Artista) para " | " para que os
# .bat possam quebrar a linha no ULTIMO " - " (delims=|) sem se confundir
# com hifens dentro do titulo (Get-A-Way, Re-Recorded, Mix - Extended...).
# Roda no inicio de cada baixar-*.bat: rapido, idempotente, seguro p/ editar.

import glob
import os

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "listas")
DST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "listas_norm")

os.makedirs(DST, exist_ok=True)

for src in glob.glob(os.path.join(SRC, "*.txt")):
    name = os.path.basename(src)
    if name == "falhas.txt" or name.startswith("_"):
        continue
    with open(src, encoding="utf-8", errors="replace") as f:
        lines = f.read().splitlines()
    out = []
    for line in lines:
        head, sep, tail = line.rpartition(" - ")
        out.append(head + " | " + tail if sep else line)
    with open(os.path.join(DST, name), "w", encoding="utf-8", newline="\r\n") as f:
        f.write("\n".join(out) + ("\n" if out else ""))
