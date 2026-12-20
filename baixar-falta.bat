@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion
cd /d "%~dp0"

set "FFMPEG_DIR=C:\Users\pc\AppData\Local\Microsoft\WinGet\Packages\yt-dlp.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-N-129398-gbfce5ca571-win64-gpl\bin"
set "DENO_DIR=C:\Users\pc\AppData\Local\Microsoft\WinGet\Packages\DenoLand.Deno_Microsoft.Winget.Source_8wekyb3d8bbwe"
set "YTDLP=C:\Users\pc\AppData\Local\Microsoft\WinGet\Packages\yt-dlp.yt-dlp_Microsoft.Winget.Source_8wekyb3d8bbwe\yt-dlp.exe"
set "PATH=%FFMPEG_DIR%;%DENO_DIR%;%PATH%"

for %%G in (rock-int internacional rock-br) do (
    if not exist "D:\mp3\%%G" mkdir "D:\mp3\%%G"
    for /f "usebackq tokens=1* delims=|" %%A in ("listas_norm\falta-%%G.txt") do (
        set "ART=%%B"
        if defined ART set "ART=!ART:~1!"
        if not defined ART set "ART=_Outros"
        if not exist "D:\mp3\%%G\!ART!" mkdir "D:\mp3\%%G\!ART!"
        echo.
        echo === [%%G] %%A-%%B
        if exist "D:\mp3\%%G\!ART!\%%A-%%B.*" (
            echo   ja existe, pulando
        ) else (
            set DLARGS=-x --audio-format mp3 --audio-quality 0 --remote-components ejs:github --no-playlist --no-overwrites --ignore-errors --retries 3 -o "D:\mp3\%%G\!ART!\%%A-%%B.%%(ext)s" "ytsearch1:%%A-%%B"
            call _dl_falta.bat
        )
    )
)
echo.
echo === PRONTO!
