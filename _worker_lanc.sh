#!/bin/bash
cd "C:/Users/pc/Desktop/musicas"
for lst in listas/lanc-2026-*.txt; do
  g=$(basename "$lst" .txt | sed 's/lanc-2026-//')
  while IFS= read -r line; do
    [ -z "$line" ] && continue
    tit="${line%% - *}"; art="${line##* - }"
    out="mp3/$g/00-Lancamentos-2026/$art/$tit - $art"
    ls "$out".* >/dev/null 2>&1 && continue
    export DLARGS="-x --audio-format mp3 --audio-quality 0 --remote-components ejs:github --no-playlist --no-overwrites --ignore-errors --retries 3 -o \"$out.%(ext)s\" \"ytsearch1:$line\""; cmd //c _dl.bat >/dev/null 2>&1
  done < "$lst"
done
echo "WORKER LANC FIM"
