@echo off
chcp 65001
cd /d "%~dp0" || exit /b 1

:: Überprüfe, ob .gitignore existiert, und erstelle eine, falls nicht vorhanden
if not exist .gitignore (
    echo *.aux > .gitignore
    echo *.log >> .gitignore
    echo *.out >> .gitignore
    echo *.synctex.gz >> .gitignore
    echo .gitignore erstellt mit Standard-LaTeX-Ausschlüssen.
)

:: Überprüfe Git-Status
git status

:: Neue Änderungen bei Bedarf committen.
git add . || goto :fehler
git add 2/html/ || goto :fehler
git diff --cached --quiet
if errorlevel 2 goto :fehler
if errorlevel 1 (
    git commit -m "Automatischer Commit: Änderungen im gesamten Repository und explizites Update für 2/html/ vom %date% %time%" || goto :fehler
) else (
    echo Keine neuen Änderungen. Bereits erstellte Commits werden ebenfalls übertragen.
)

:: Auch bei sauberem Arbeitsverzeichnis ausstehende Commits pushen.
git push origin main || goto :pushfehler
echo Push erfolgreich. Alle lokalen Commits auf main sind auf GitHub.
pause
exit /b 0

:fehler
echo Fehler beim Vorbereiten des Commits. Push abgebrochen.
pause
exit /b 1

:pushfehler
echo Fehler beim Pushen zum Repository. Lokale Commits bleiben erhalten.
pause
exit /b 1
