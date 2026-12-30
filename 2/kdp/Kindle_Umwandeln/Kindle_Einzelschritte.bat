@echo off
cd /d "%~dp0"
set "ZIEL=%USERPROFILE%\Downloads\eBooks_zum_Umwandeln"
if not exist "%ZIEL%" mkdir "%ZIEL%"
set "PS=powershell -NoProfile -STA -ExecutionPolicy Bypass -File"
:menue
echo.
echo   1  Geaenderte PDFs aus dem Repo holen
echo   2  In Kindle Create umwandeln (Kindle Create muss offen sein)
echo   3  Fertige KPF-Dateien im Repo ablegen
echo   0  Ende
echo.
set "W="
set /p "W=Auswahl: "
if "%W%"=="1" %PS% "%~dp0Buecher.ps1" -Schritt holen -Ordner "%ZIEL%"
if "%W%"=="2" goto wandeln
if "%W%"=="3" %PS% "%~dp0Buecher.ps1" -Schritt ablegen -Ordner "%ZIEL%"
if "%W%"=="0" exit /b
goto menue
:wandeln
set "N=2"
set /p "N=Wie viele Buecher? (Enter = 2 zum Testen, 0 = alle): "
%PS% "%~dp0Umwandeln.ps1" -Anzahl %N% -Ordner "%ZIEL%"
goto menue
