@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion
cd /d "%~dp0"

rem Garante ffmpeg e deno (instalados pelo winget) no PATH
set "FFMPEG_DIR=C:\Users\pc\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
set "DENO_DIR=C:\Users\pc\AppData\Local\Microsoft\WinGet\Packages\DenoLand.Deno_Microsoft.Winget.Source_8wekyb3d8bbwe"
if exist "%FFMPEG_DIR%\ffmpeg.exe" set "PATH=%FFMPEG_DIR%;%PATH%"
if exist "%DENO_DIR%\deno.exe" set "PATH=%DENO_DIR%;%PATH%"

if not exist videos mkdir videos

rem Baixa em ate 720p preferindo H.264 + AAC (formato mais aceito pelas centrais)
rem Cada linha das listas tem formato: Titulo - Artista/Programa
for %%G in (sertanejo-universitario sertanejo-modao sertanejo-raiz pagode pagode-antigo samba funk funk-antigo funknejo trapnejo forro piseiro arrocha brega tecnobrega gospel internacional pop-br reggaeton axe rock-br rock-int rap flashback mpb country eletronica romantica reggae freestyle infantil oldies jovem-guarda bolero italiana disco-br lambada) do (
    if not exist "listas\videos-%%G.txt" (
        echo !! lista nao encontrada: listas\videos-%%G.txt
    ) else (
        if not exist "videos\%%G" mkdir "videos\%%G"
        for /f "usebackq tokens=1* delims=|" %%A in ("listas_norm\videos-%%G.txt") do (
            set "ART=%%B"
            if defined ART set "ART=!ART:~1!"
            if not defined ART set "ART=_Outros"
            if not exist "videos\%%G\!ART!" mkdir "videos\%%G\!ART!"
            echo.
            echo === [VIDEO %%G] %%A-%%B
            if exist "videos\%%G\!ART!\%%A-%%B.*" (
                echo   ja existe, pulando
            ) else (
                set DLARGS=-S "res:720,vcodec:h264,acodec:m4a" --merge-output-format mp4 --postprocessor-args "-c:v copy -c:a aac" --remote-components ejs:github --no-playlist --no-overwrites --ignore-errors --retries 3 -o "videos\%%G\!ART!\%%A-%%B.%%(ext)s" "ytsearch1:%%A-%%B"
                call _dl.bat
            )
        )
    )
)

rem Lancamentos 2026 em video: videos\<genero>\00-Lancamentos-2026\<artista>\
for %%G in (sertanejo-universitario forro piseiro funk funknejo pagode gospel internacional pop-br reggaeton arrocha eletronica) do (
    if exist "listas\lanc-2026-%%G.txt" (
        for /f "usebackq tokens=1* delims=|" %%A in ("listas_norm\lanc-2026-%%G.txt") do (
            set "ART=%%B"
            if defined ART set "ART=!ART:~1!"
            if not defined ART set "ART=_Outros"
            if not exist "videos\%%G\00-Lancamentos-2026\!ART!" mkdir "videos\%%G\00-Lancamentos-2026\!ART!"
            echo.
            echo === [VIDEO LANC %%G] %%A-%%B
            if exist "videos\%%G\00-Lancamentos-2026\!ART!\%%A-%%B.*" (
                echo   ja existe, pulando
            ) else (
                set DLARGS=-S "res:720,vcodec:h264,acodec:m4a" --merge-output-format mp4 --postprocessor-args "-c:v copy -c:a aac" --remote-components ejs:github --no-playlist --no-overwrites --ignore-errors --retries 3 -o "videos\%%G\00-Lancamentos-2026\!ART!\%%A-%%B.%%(ext)s" "ytsearch1:%%A-%%B"
                call _dl.bat
            )
        )
    )
)

echo.
echo === PRONTO! Os videos estao na pasta videos\
pause
