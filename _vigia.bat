@echo off
rem Vigia: religa os .bat de download se morrerem
cd /d "C:\Users\pc\Desktop\musicas"
:loop
powershell -NoProfile -Command "$d='C:\Users\pc\Desktop\musicas'; foreach ($b in @('baixar-musicas.bat','baixar-musicas-b.bat','baixar-videos.bat','baixar-flashback.bat')) { $p=(Get-CimInstance Win32_Process -Filter \"Name='cmd.exe'\" | Where-Object { $_.CommandLine -like ('*'+$b+'*') -and $_.CommandLine -notlike '*vigia*' }); if (-not $p) { Start-Process -FilePath 'cmd.exe' -ArgumentList '/c',$b -WorkingDirectory $d -WindowStyle Minimized } }"
"%SystemRoot%\System32\timeout.exe" /t 60 /nobreak >nul
goto loop
