@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion
cd /d "%~dp0"

rem Frente dedicada aos generos ANTIGOS (flashback primeiro, depois freestyle,
rem oldies e os classicos BR). Duplicatas sao puladas por "ja existe" e
rem --no-overwrites, entao pode rodar junto das outras frentes sem conflito.

set "FFMPEG_DIR=C:\Users\pc\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
set "DENO_DIR=C:\Users\pc\AppData\Local\Microsoft\WinGet\Packages\DenoLand.Deno_Microsoft.Winget.Source_8wekyb3d8bbwe"
if exist "%FFMPEG_DIR%\ffmpeg.exe" set "PATH=%FFMPEG_DIR%;%PATH%"
if exist "%DENO_DIR%\deno.exe" set "PATH=%DENO_DIR%;%PATH%"

if not exist mp3 mkdir mp3
python "%~dp0_norm.py" >nul 2>&1

for %%G in (flashback freestyle oldies disco-br italiana jovem-guarda bolero) do (
    if not exist "listas\%%G.txt" (
        echo !! lista nao encontrada: listas\%%G.txt
    ) else (
        if not exist "mp3\%%G" mkdir "mp3\%%G"
        for /f "usebackq tokens=1* delims=|" %%A in ("listas_norm\%%G.txt") do (
            set "ART=%%B"
            if defined ART set "ART=!ART:~1!"
            if not defined ART set "ART=_Outros"
            if not exist "mp3\%%G\!ART!" mkdir "mp3\%%G\!ART!"
            echo.
            echo === [%%G] %%A-%%B
            if exist "mp3\%%G\!ART!\%%A-%%B.*" (
                echo   ja existe, pulando
            ) else (
                set DLARGS=-x --audio-format mp3 --audio-quality 0 --remote-components ejs:github --no-playlist --no-overwrites --ignore-errors --retries 3 -o "mp3\%%G\!ART!\%%A-%%B.%%(ext)s" "ytsearch1:%%A-%%B"
                call _dl.bat
            )
        )
    )
)

echo.
echo === PRONTO! Frente flashback concluida.
pause
