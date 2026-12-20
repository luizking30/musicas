@echo off
setlocal enabledelayedexpansion
set "TMPLOG=%TEMP%\dl_%RANDOM%%RANDOM%.log"
set "STACK=--force-ipv4"

for /l %%R in (1,1,6) do (
    "%YTDLP%" %STACK% --sleep-requests 1 -N 8 %DLARGS% > "%TMPLOG%" 2>&1
    findstr /i /c:"not a bot" /c:"Too Many Requests" /c:"HTTP Error 429" "%TMPLOG%" >nul
    if errorlevel 1 (
        findstr /i /c:"ERROR" "%TMPLOG%" >nul && echo FALHOU: %DLARGS% >> "%~dp0listas\falhas.txt"
        type "%TMPLOG%"
        del "%TMPLOG%" 2>nul
        exit /b 0
    )
    echo   !! bloqueio detectado, tentativa %%R - pausando 120s e trocando de pilha
    if "!STACK!"=="--force-ipv4" (set "STACK=--force-ipv6") else (set "STACK=--force-ipv4")
    "%SystemRoot%\System32\timeout.exe" /t 120 /nobreak >nul
)

echo FALHOU: %DLARGS% >> "%~dp0listas\falhas.txt"
type "%TMPLOG%"
del "%TMPLOG%" 2>nul
exit /b 1
