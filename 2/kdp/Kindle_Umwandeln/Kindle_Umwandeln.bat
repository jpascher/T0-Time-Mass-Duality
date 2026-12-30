@echo off
rem Ein Doppelklick erledigt alles ohne Rueckfrage:
rem auf die neuen PDFs warten, falls sie noch entstehen, geaenderte PDFs holen,
rem in Kindle Create umwandeln, KPF-Dateien im Repo ablegen.
rem Einzelne Schritte und Probelauf: Kindle_Einzelschritte.bat
cd /d "%~dp0"
title eBooks mit Kindle Create umwandeln
set "ZIEL=%USERPROFILE%\Downloads\eBooks_zum_Umwandeln"
if not exist "%ZIEL%" mkdir "%ZIEL%"
set "PS=powershell -NoProfile -STA -ExecutionPolicy Bypass -File"
set "ENDE=Fertig."

%PS% "%~dp0Warten.ps1" -Ordner "%ZIEL%"

echo.
echo === 1 von 3: geaenderte PDFs holen ===
%PS% "%~dp0Buecher.ps1" -Schritt holen -Ordner "%ZIEL%"

echo.
echo === 2 von 3: in Kindle Create umwandeln ===
echo Maus und Tastatur bitte nicht benutzen. Abbrechen: Esc gedrueckt halten.
set "V=0"
:versuch
set /a V+=1
%PS% "%~dp0Umwandeln.ps1" -Ordner "%ZIEL%"
if errorlevel 2 goto esc
if not errorlevel 1 goto ablegen
if %V% GEQ 3 goto halt
echo Angehalten. Neuer Versuch in 10 Sekunden.
timeout /t 10 /nobreak >nul
goto versuch
:halt
set "ENDE=Nach drei Versuchen angehalten. Der Grund steht in %ZIEL%\umwandeln_log.txt"
goto ablegen
:esc
set "ENDE=Mit Esc abgebrochen. Beim naechsten Start geht es dort weiter."

:ablegen
echo.
echo === 3 von 3: KPF-Dateien pruefen und im Repo ablegen ===
%PS% "%~dp0Buecher.ps1" -Schritt ablegen -Ordner "%ZIEL%"
echo.
echo %ENDE%
echo Dieses Fenster schliesst sich nach zehn Minuten von selbst.
timeout /t 600 >nul
