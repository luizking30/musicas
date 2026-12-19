@echo off
rem Wrapper resiliente do yt-dlp. Os argumentos vem na variavel DLARGS
rem (passar por %* corrompe o %%(ext)s do template de nome de arquivo).
rem - detecta bloqueio real ("not a bot"/"Too Many Requests"), pausa 120s e retenta
rem - alterna IPv4/IPv6 entre tentativas
rem - ao esgotar tentativas, loga em listas\falhas.txt
rem (cookies do Chrome abandonados: APPB do Chrome 127+ trava o DB - falso positivo)

setlocal enabledelayedexpansion
set "TMPLOG=%TEMP%\dl_%RANDOM%%RANDOM%.log"
set "STACK=--force-ipv6"

for /l %%R in (1,1,6) do (
    yt-dlp %STACK% --cookies "%~dp0cookies.txt" --sleep-requests 1 -N 8 %DLARGS% > "%TMPLOG%" 2>&1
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
