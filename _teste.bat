@echo off
setlocal enabledelayedexpansion
for %%G in (funk) do (
    for /f "usebackq tokens=1* delims=-" %%A in ("listas\funknejo.txt") do (
        set "ART=%%B"
        if defined ART set "ART=!ART:~1!"
        set DLARGS=-x --audio-format mp3 --audio-quality 0 --remote-components ejs:github --no-playlist --no-overwrites --ignore-errors --retries 3 -o "mp3\%%G\!ART!\%%A-%%B.%%(ext)s" "ytsearch1:%%A-%%B"
        echo DLARGS=[!DLARGS!]
        exit /b
    )
)
