@echo off
chcp 65001 >nul
cd /d "%~dp0" || exit /b 1

:: Dieses Skript committet Änderungen auf main und integriert vor dem Push
:: zuerst den aktuellen Stand von origin/main per Rebase.

:: Sicherstellen, dass wir den Branch pushen, den dieses Skript erwartet.
for /f "delims=" %%B in ('git branch --show-current') do set "CURRENT_BRANCH=%%B"
if /I not "%CURRENT_BRANCH%"=="main" (
    echo Fehler: Dieses Skript muss auf dem Branch main laufen.
    echo Aktueller Branch: %CURRENT_BRANCH%
    goto :fehler
)

:: Überprüfe, ob .gitignore existiert, und erstelle eine, falls nicht vorhanden.
if not exist .gitignore (
    echo *.aux> .gitignore
    echo *.log>> .gitignore
    echo *.out>> .gitignore
    echo *.synctex.gz>> .gitignore
    echo .gitignore erstellt mit Standard-LaTeX-Ausschlüssen.
)

:: Status vor dem Aktualisieren anzeigen. Dieser Status kann origin/main
:: noch nicht berücksichtigen; der Rebase weiter unten holt den Remote-Stand.
git status --short --branch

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

:: GitHub-Änderungen holen und lokale Commits darauf neu aufsetzen.
:: Bei Konflikten bleibt der Rebase zur manuellen Auflösung angehalten.
git pull --rebase origin main || goto :pullfehler

:: Auch bei sauberem Arbeitsverzeichnis ausstehende Commits pushen.
git push origin main || goto :pushfehler
echo Push erfolgreich. Alle lokalen Commits auf main sind auf GitHub.
pause
exit /b 0

:fehler
echo Fehler beim Vorbereiten des Commits. Push abgebrochen.
pause
exit /b 1

:pullfehler
echo GitHub-Stand konnte nicht integriert werden oder der Rebase hat Konflikte.
echo Pruefe mit "git status" die betroffenen Dateien und loese Konflikte.
echo Danach: git add ^<Dateien^> und git rebase --continue.
echo Bei Abbruch: git rebase --abort. Anschliessend dieses Skript erneut starten.
pause
exit /b 1

:pushfehler
echo Fehler beim Pushen zum Repository. Lokale Commits bleiben erhalten.
pause
exit /b 1
