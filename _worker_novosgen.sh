#!/bin/bash
cd "C:/Users/pc/Desktop/musicas"
for g in oldies jovem-guarda bolero italiana disco-br lambada; do
  while IFS= read -r line; do
    [ -z "$line" ] && continue
    tit="${line%% - *}"; art="${line##* - }"
    out="mp3/$g/$art/$tit - $art"
    ls "$out".* >/dev/null 2>&1 && continue
    export DLARGS="-x --audio-format mp3 --audio-quality 0 --remote-components ejs:github --no-playlist --no-overwrites --ignore-errors --retries 3 -o \"$out.%(ext)s\" \"ytsearch1:$line\""
    cmd //c _dl.bat >/dev/null 2>&1
  done < "listas/$g.txt"
done
echo "WORKER NOVOSGEN FIM"
