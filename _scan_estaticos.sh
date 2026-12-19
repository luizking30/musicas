#!/bin/bash
cd "C:/Users/pc/Desktop/musicas"
FF="/c/Users/pc/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.1-full_build/bin/ffmpeg.exe"
OUT="listas/videos-estaticos.txt"
> "$OUT"
find videos -name '*.mp4' | while read f; do
  n=$("$FF" -i "$f" -vf "select='gt(scene,0.04)',metadata=mode=print" -an -f null - </dev/null 2>&1 | grep -c 'lavfi.scene_score')
  if [ "$n" -lt 10 ]; then
    echo "$n|$f" >> "$OUT"
    echo "STATIC($n): $f"
  fi
done
echo "SCAN FIM - $(wc -l < "$OUT") estaticos"
