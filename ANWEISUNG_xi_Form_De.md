# Anweisung: einheitliche Form ξ = 2√G·m

Stand 25. Dezember 2026. Entscheidung von Johann: Im ganzen Korpus gilt **ξ = 2√G·m** (m steht außerhalb der Wurzel). Diese Datei ist eine Arbeitsanweisung für den nächsten Chat und gehört nicht zum Korpus. Nach getaner Arbeit kann sie gelöscht werden.

## 1. Worum es geht

Im Korpus stehen zwei Formen nebeneinander, die nicht gleichwertig sind.

| | alte Form, wird ersetzt | gültige Form |
|---|---|---|
| Beziehung | ξ = 2√(G·m) | **ξ = 2√G·m = 2m/m_P** |
| nach G aufgelöst | G = ξ²/(4m), Dimension 1/Energie, passt nicht | **G = ξ²/(4m²)**, Dimension 1/Energie², passt |
| mit G = 1 | m = ξ²/4 | **m = ξ/2** |
| Grundmasse m₀ = ξ/2 eingesetzt | G = ξ/2, Widerspruch zu G = 1 | **G = 1**, geht auf |

Mit der gültigen Form ist auch 2·G·m₀ = ξ·ℓ_P = L₀. Dok. 052, 054, 055, 062, 067, 068 und 153 verwenden sie schon. Video 31 (De und En) ebenfalls, dort ist nichts zu tun.

## 2. Was sich nicht ändert

- **Die Zahlenwerte von G.** Sie kommen aus der Leiter: m_e/m_P = 8/(3π³)·ξ^(11/2) und G = 64/(9π⁶)·ξ¹¹·ħc/m_e² = 6,672·10⁻¹¹ (Dok. 045, 383).
- **Die SI-Formel G = ξ²/(4m_e)·C_conv·K_frak** (Dok. 012 und viele andere). Sie bleibt als Zahlenformel richtig und wird nicht überall umgeschrieben. C_conv trägt die fehlende Dimension und den Teilchenfaktor: C_conv·K_frak = ħc·f_e²/m_e, mit f_e aus Abschnitt 3. Diese Einordnung gehört nach Dok. 012; in den anderen Dokumenten genügt der vorhandene Verweis darauf.

## 3. Dok. 045 (De/En und Prüfskript)

Die Grundform in Abschnitt 1 umstellen, alles Folgende nachziehen:

- ξᵢ = 2mᵢ, ξᵢ = fᵢ·ξ, mᵢ = ξ·fᵢ/2 (Massen in Planck-Massen). Die Probe lautet ξᵢ²/(4mᵢ²) = 1 = G.
- fᵢ = 4rᵢ/(πN)·ξ^(pᵢ+3), für das Elektron f_e = 16/(3πN)·ξ^(9/2).
- Im Verhältnis kürzt sich N: f_μ/f_e = m_μ/m_e = (12/5)·ξ^(−1/2) = 207,85.
- Im Abstract steht f_e ∝ ξ^(7/4), neu ξ^(9/2).

| | fᵢ aus Messung | fᵢ mit N = 10 | fᵢ mit N = π² |
|---|---|---|---|
| e | 6,278·10⁻¹⁹ | 6,195·10⁻¹⁹ | 6,277·10⁻¹⁹ |
| μ | 1,298·10⁻¹⁶ | 1,288·10⁻¹⁶ | 1,305·10⁻¹⁶ |
| τ | 2,183·10⁻¹⁵ | 2,188·10⁻¹⁵ | 2,217·10⁻¹⁵ |

Unverändert bleiben die Massenabweichungen, die Tabelle für G, der Abschnitt über π² und D₄ und das Ergebnis.

Der Abschnitt „Wie die Rechnung zu ihrer heutigen Form kam“ beschreibt den Stand vom August 2025 mit ξᵢ = 2√mᵢ. Das ist historisch richtig und bleibt. Einen Satz ergänzen: Heute gilt ξ = 2√G·m, weil nur damit die Dimension stimmt und m₀ = ξ/2 auf G = 1 führt. Die Aussage im Abstract und in Abschnitt 2, die Beziehung habe schon 2025 so dagestanden, entsprechend anpassen.

Prüfskript `2/python/Dok045_Skripte/pruef_045_G_natuerlich.py`: Funktion `f`, `fm` und die Prüfungen in Teil 1 und 2 umstellen, Kopftext anpassen, die Zahl n/n im Dokument und im Changelog mitführen.

## 4. Weitere Stellen mit der alten Form

Gefunden in den deutschen Quellen, Zeilen vom 25. Dezember. Die englischen Fassungen haben dieselben Stellen mit anderen Zeilennummern.

| Dok. | Zeile | Hinweis |
|---|---|---|
| 010 | 338, 343 | Dasselbe Dokument schreibt in Zeile 255 schon 2√G·E |
| 012 | 34, 35, 85, 105, 123 und Dimensionsprüfung ab 161 | Hauptstelle. Mit G = ξ²/(4m²) geht die Dimensionsprüfung auf. Den Abschnitt „Erster Umrechnungsfaktor“ (E_char) daraufhin durchlesen; E_char hebt sich ohnehin heraus |
| 013 | 36, 55, 164 | |
| 016 | 26, 32, 161 und Dimensionsanalyse | m_char = ξ/2 steht dort schon. Aus G = ξ/2 = 6,67·10⁻⁵ wird G = 1. Folgerechnungen prüfen |
| 029 | 215 | |
| 028, 116 | 116: Zeile 265; 028: Stelle mit 6.667·10⁻⁵ | wie 016. Dort steht auch ein Faktor K_SI = 1,00115·10⁻⁶, der zu G = ξ/2 passend gewählt ist; er entfällt mit G = 1 oder wird als alte Rechnung gekennzeichnet |
| 061 | 879 | G = ξ²/(4m) ohne C_conv |
| 149 | 332, 335, 338 | wie 016; der Hinweis zur Dimensionalität in Zeile 338 entfällt oder wird umgeschrieben |
| 172 | 339 | |
| 180 | 150, 152 | |
| 282 | 439 | samt `2/python/Dok282_Skripte/README.md` |

G = ξ²/(4m) ohne C_conv steht außerdem in 329 (Zeile 323) und 354 (Zeilen 325, 342); dort jeweils prüfen, ob die Grundbeziehung oder die SI-Zahlenformel gemeint ist. Dok. 052 behandelt in Zeile 167 beide Formen und sagt schon, dass sie nicht gleichwertig sind. Dort steht die Wurzelform eingerahmt als „universelle Definition“; das an die Entscheidung anpassen.

Suchmuster (aus `2/Sources/ch`):

```
grep -nP '2\s*(\\,)?\s*\\sqrt\{\s*G\s*(\\cdot|\\,|~)?\s*(m|E|M)' *_ch.tex
grep -nP 'frac\{\\xi(par)?(_0)?\^2\}\{4\s*(\\,)?\s*(m|\\cdot)' *_ch.tex
```

Zusätzlich in `2/html` und `2/python` nach `2√(G` suchen (z. B. `einheiten_reform_de_.html`, `G_drei_formeln_bedeutung.py`). Alte Changelogs und Archivdateien bleiben, wie sie sind.

## 5. Arbeitsregeln

- Erst jedes Dokument an der Stelle lesen, dann ändern. Keine blinde Massenersetzung: Manche Folgerechnung hängt an m = ξ²/4 oder an G = ξ/2.
- Kein `sed`, sondern exakter Ersatz. De und En immer gemeinsam.
- Die Texte stehen danach in der gültigen Form da, ohne „früher stand hier“.
- PDFs über die Header-Dokumente in `2/Sources/wr_standalone_A4` mit LuaLaTeX neu bauen.
- Dok. 190: ein neuer R-Eintrag, denn ältere Dokumente werden korrigiert. Die höchste Nummer ist jetzt R201; vor dem Eintragen nachsehen. Den Stand (`Stand R…` / `as of R…`) mitziehen. Danach `python3 2/python/Dok190_Skripte/pruef_190_de_en_abgleich.py`, bis 0 Abweichungen gemeldet werden.
- Kein eigener Changelog-Eintrag für die reine Korrektur. Nur die Prüfzahl im Eintrag zu Dok. 045 anpassen, falls sie sich ändert.
- `python3 2/python/Korpus_Pruefung/pruef_statusmarker.py` muss 0 Befunde melden.
- Die Bücher enthalten noch die alten Fassungen; Bücher und KDP nur auf Johanns Wunsch anfassen.
