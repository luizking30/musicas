#!/bin/bash
cd "C:/Users/pc/Desktop/musicas"
FILA="$1"
while IFS=$'\t' read -r g art need; do
  [ -z "$g" ] && continue
  # conta arquivos na pasta do artista; se ja tem >=10 pula
  n=$(ls "mp3/$g/$art/" 2>/dev/null | wc -l)
  [ "$n" -ge 10 ] && continue
  k=$((10 - n)); [ "$k" -gt "$need" ] && k=$need
  [ "$k" -lt 1 ] && continue
  export DLARGS="-x --audio-format mp3 --audio-quality 0 --remote-components ejs:github --no-overwrites --ignore-errors --retries 2 -o \"mp3\$g\$art\%(title)s.%%(ext)s\" \"ytsearch$k:$art\""
  cmd //c _dl.bat >/dev/null 2>&1
done < "$FILA"
echo "AUTOFILL $FILA FIM"
