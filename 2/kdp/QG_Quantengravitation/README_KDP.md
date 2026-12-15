# Quantengravitation in der FFGFT / Quantum Gravity in FFGFT

Arbeitsstand für Johann Pascher, 11. Dezember 2026. Geplant sind je ein Taschenbuch und ein Hardcover auf Deutsch und Englisch im Format 6 × 9 Zoll. Das eBook folgt später.

## Weiterarbeit in der Cloud

Aus dem Stammverzeichnis des vollständigen Repositorys in einer Linux-Umgebung mit Python 3, LuaLaTeX und Korpus-Schriften arbeiten. Die Einrichtung ist in [setup_build_env.sh](../../../setup_build_env.sh) beschrieben. Die A4-Fassungen und Dok. 401 bleiben unverändert.

```bash
set -eu
build=$(mktemp -d)
echo "$build"
python3 -B 2/kdp/QG_Quantengravitation/book.py "$build"
cd "$build"
for lang in De En; do
  for pass in 1 2 3; do
    lualatex -halt-on-error -interaction=nonstopmode "Quantengravitation_$lang.tex"
  done
  pdfinfo "Quantengravitation_$lang.pdf"
  pdffonts "Quantengravitation_$lang.pdf"
done
```

Der Generator liest Dok. 403 ([Kapitelquellen](../../Sources/ch/) `403_Quantengravitation_*`, [Prüfskripte](../../python/Dok403_Skripte/), [Lean-Modul](../../lean/Dok339_Pilot/FfgftPilot/Quantengravitation.lean)), die Buchpräambeln, die Statuslegenden und die Prüfskripte ein. Die 21 zweisprachigen Beispiele stehen in cases.txt. charts.py berechnet aus den Formeln die Kurven und Tabellen. Nur geprüfte Formelausdrücke verwenden.

Die Dateien in cover/ sind Vorderseitenentwürfe. cover.py erzeugt sie vom Repository-Stamm aus mit ReportLab und PyMuPDF neu und überschreibt die vorhandenen Vorderseiten.

## Offene Arbeiten

- Beide erweiterten Buchfassungen erstmals kompilieren. Zielumfang etwa 100 bis 120 Seiten je Sprache. Inhalt, Formelsatz, Diagramme, Seitenumbrüche, Querverweise und Schrifteinbettung prüfen.
- Nach Festlegung von Papier und endgültiger Seitenzahl vier vollständige Druckumschläge mit Rücken und Rückseite nach den [KDP-Vorlagen](https://kdp.amazon.com/cover-calculator) setzen.
- Innenblöcke und Umschläge in der KDP-Druckvorschau prüfen. Preise, Rechte und Angaben zur KI-Nutzung vor der Veröffentlichung klären.
