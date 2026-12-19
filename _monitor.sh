#!/bin/bash
# monitor: loga contagem de arquivos + processos a cada 5min
while true; do
  mp3=$(find mp3 -name '*.mp3' 2>/dev/null | wc -l)
  mp4=$(find videos -name '*.mp4' 2>/dev/null | wc -l)
  ytdlp=$(powershell.exe -Command "(Get-Process yt-dlp -ErrorAction SilentlyContinue).Count" 2>/dev/null | tr -d '\r' | tail -1)
  echo "$(date '+%H:%M') mp3=$mp3 mp4=$mp4 ytdlp=$ytdlp" >> monitor_status.log
  sleep 300
done
