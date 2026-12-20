@echo off
rem ------------------------------------------------------------
rem  Dok406_einspielen.bat
rem  Spielt den Commit zu Dok. 406 in das lokale Repository ein
rem  und pusht ihn nach GitHub.
rem
rem  Gebrauch: Diese Datei und Dok406_Nichtschliessung_Perioden.patch
rem  in den Hauptordner von B18 legen (dort, wo der Ordner .git liegt),
rem  dann doppelklicken.
rem ------------------------------------------------------------
chcp 65001 >nul
setlocal
cd /d "%~dp0"

set PATCH=Dok406_Nichtschliessung_Perioden.patch

if not exist ".git" (
  echo FEHLER: Dieser Ordner ist kein Git-Repository.
  echo Die Datei muss im Hauptordner von B18 liegen, neben dem Ordner .git.
  goto ende
)
if not exist "%PATCH%" (
  echo FEHLER: %PATCH% nicht gefunden.
  echo Bitte die Patch-Datei in denselben Ordner wie diese .bat legen.
  goto ende
)

echo.
echo === 1. Neuesten Stand von GitHub holen ===
git pull
if errorlevel 1 (
  echo FEHLER bei git pull. Es wurde nichts geaendert.
  goto ende
)

echo.
echo === 2. Commit zu Dok. 406 einspielen ===
git am "%PATCH%"
if errorlevel 1 (
  echo.
  echo FEHLER: Der Patch liess sich nicht sauber einspielen.
  echo Der Versuch wird rueckgaengig gemacht, das Repository bleibt wie vorher.
  git am --abort
  echo Bitte die Ausgabe oben an Claude schicken.
  goto ende
)

echo.
echo === 3. Nach GitHub pushen ===
git push
if errorlevel 1 (
  echo FEHLER bei git push. Der Commit ist lokal vorhanden, aber noch nicht auf GitHub.
  goto ende
)

echo.
echo === Fertig ===
git log -1 --oneline
del "%PATCH%"
echo Die Patch-Datei wurde entfernt. Die Lean-Pruefung auf GitHub startet jetzt automatisch.

:ende
echo.
pause
endlocal
