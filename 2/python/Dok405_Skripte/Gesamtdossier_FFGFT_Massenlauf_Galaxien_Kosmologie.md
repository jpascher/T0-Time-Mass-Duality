# Gesamtdossier: FFGFT-Massenlauf, Galaxienrotation und kosmologische Projektion

**Arbeitsstand:** 14. Dezember 2026  
**Dokumenttyp:** eigenständige wissenschaftliche Prüf- und Ergebnissynthese  
**Gegenstand:** die im Forschungsbeitrag dokumentierten Rechnungen zum Zeit-Masse-Lauf, zu Rotverschiebung und Weglänge, zur A142-Feldgleichung, zur Galaxienrotation und zum Vergleich mit externen Beobachtungs- und Simulationsarbeiten.

Dieses Dossier bündelt die bisherigen Prüfungen und Rechenaufzeichnungen. Es führt keine noch offene Korpusannahme stillschweigend als Ergebnis ein. Einzelne Tabellen, vollständige Residuen und ausführbare Rechenwege liegen in den unten genannten Prüfprotokollen, Skripten und Datendateien. Bestehende Korpusdokumente werden durch dieses Dossier nicht ersetzt.

## 1. Ergebnis in Kürze

Die FFGFT enthält bereits mehrere mathematisch nutzbare Vorwärtsbeziehungen. Insbesondere bildet A142 eine **vorgegebene** Quelldichte auf ein Massenfeld ab; Dok. 389 verbindet den Gradienten des logarithmischen Massenfelds mit einer gravitativen Quelldichte; Dok. 201/308 geben einen lokalen Niedrigbeschleunigungssektor an; A050 und Dok. 295 liefern eine diskrete Skalenrekursion und eine interne Phasen-/Spiralbeschreibung. Die Prüfungen zeigen, dass diese Teile echte, nachrechenbare Struktur besitzen.

Die entscheidende Einschränkung liegt jeweils im Anschluss zwischen den Teilen: Die Quelle, Randbedingungen und Beobachterzuordnungen werden nicht überall aus derselben Dynamik ausgewählt. Für Galaxien ist die Lücke vor allem die unabhängige Wahl der in A142 einzusetzenden Quelle ρ(r) sowie der Zusammenhang zwischen Torus-/Knotenstruktur und dieser Quelle. Für die kosmologische Spur fehlt zusätzlich eine native Abbildung von A142s Ausgleichsterm Λ_T auf die beobachtete kosmologische Größe Λ_obs. Die beiden Lücken sind verwandt, aber nicht identisch.

| Ergebnis | Status | Reichweite |
|---|---|---|
| A142 bildet eine vorgegebene glatte Quelle ρ(x) auf ein positives Massen-Eigenprofil m(x) ab | [B], bedingt auf ρ und den Operatorbereich | Mathematische Vorwärtsgleichung, keine Quelleauswahl |
| A142 und Dok. 389 enthalten unterschiedliche Quellkopplungen | [B] | Bei gleichem m und gleicher SI-Quelldichte unterscheiden sie sich um \(|\nabla\ln m|^2\) |
| Eine unabhängige FFGFT-Regel für das stellare bzw. galaktische ρ(r) wurde in den geprüften Quellen nicht gefunden | [S] | Das ist eine Lücke, keine Widerlegung |
| Das aus einer flachen Kurve rückwärts gewonnene Profil ergibt außen ρ ∼ r⁻² und M(<r) ∼ r | [B] | Rückwärtsrekonstruktion; keine Vorhersage der Quelle |
| A050/Dok. 295 und Zeit-Masse-Dualität legen eine diskrete m_n-ξ_n-Beziehung fest | [B], bedingt auf die Rekursion | Die Identifikation des Index n mit beobachteter Zeit oder Distanz bleibt [S] |
| Die einfache Exponential- und Log-Spiral-Projektion scheitert am ausgewiesenen DESI-AP-Test | [X] | Nur diese konkret getesteten Abbildungen sind ausgeschlossen |
| Die homogene A142-Toruskopplung mit Quellenauslöschung liefert konstanten m-Hintergrund | [B] | Diese homogene Lösung allein erzeugt keinen Distanzgradienten |
| NGC-3198-H-I-Profil und dünne Scheibenrechnung reproduzieren SPARC-Komponenten nahe | [B] | Plausibilitäts-/Konsistenzcheck, keine vollständige H-I-Datenwürfel-Neuanalyse |
| Der Sternkurvenfit bestimmt im untersuchten festen Profilmodell vor allem Υ_* C(i) | [B] | Gilt für globale Sternnormierung und festgehaltene Profilform |
| Eine formale statistische Entscheidung über die vollständige FFGFT-Rotationskurve | [S] | Vollständige Fehler-, Kovarianz- und Neigungsanalyse fehlt |

**Leitfrage:** Innerhalb der vorliegenden Rechnungen lässt sich die Gravitation nicht als bloß nachträglich ergänzter Quantenmechaniksektor charakterisieren. Die gemeinsame geometrische Sprache ist im Korpus angelegt. Eine vollständige Ableitung, in der Torusgeometrie, Quellenwahl, Massenprofil, Materiequantisierung und beobachtete Gravitation aus einer einzigen vollständig spezifizierten Wirkung folgen, ist durch die hier geprüften Bausteine jedoch noch nicht geschlossen. Der gegenwärtig belegte Stand ist daher: **gemeinsamer geometrischer Rahmen [B/SETZUNG je Aussage], vollständige einheitliche dynamische Auswahl [S]**.

## 2. Umfang, Korpusbezug und Statusregeln

### 2.1 Geprüfte Arbeitsgrundlage

Die Synthese stützt sich vorrangig auf:

- `Massenlauf_Projektionspruefung.md`: Herleitungen und Prüfungen zu DESI/AP, Rekursion, Torusquelle, A142, Dok. 389, kosmologischer Projektion, Casimir-Bezug und Galaxienrotation.
- `Quellenpruefung.md` (in `2/python/Dok403_Skripte/`): Auflösung von Korpus- und Literaturbelegen, insbesondere SPARC, Begeman sowie Photometrie- und Neigungsfragen.
- `Neue_Erkenntnisse.md` (in `2/python/Dok403_Skripte/`): weitere mathematische Verknüpfungen und abgeleitete Zusammenhänge.
- `README.md` (in `2/python/Dok403_Skripte/`): Gesamtprüfbericht zu Dok. 403 (Quantengravitation).
- `Gemeinsame_Wirkung.md` (in `2/python/Dok403_Skripte/`) sowie die Kapitelquellen von Dok. 403 in `2/Sources/ch/` (`403_Quantengravitation_De_ch.tex`, `403_Quantengravitation_Gemeinsame_Wirkung_De_ch.tex`, `403_Quantengravitation_Realisierung_De_ch.tex`): Wirkung, gemeinsame Geometrie, Projektions- und Realisierungsfragen.
- Die zugehörigen Python-Prüfskripte und CSV-Daten im selben Verzeichnis.

Die primären Theorieanker sind A020, A040, A050, A075, A142 sowie Dok. 026, 190, 201, 280, 295, 308, 312, 313, 322, 327, 350, 384, 389, 392, 398, 403 und 404 samt einschlägigen Korrekturregistern, insbesondere R67/R69/R71/R137/R153/R167/R174/R176. Die vollständigen Dokumentnummern werden jeweils mit „Dok.“ bzw. „A“ angegeben, damit sie im Korpus auffindbar bleiben. Die genaue Zuordnung der Aussagen ist zusätzlich in den genannten Prüfprotokollen verlinkt.

### 2.2 Verbindliche Statusmarker

Dieses Dokument verwendet ausschließlich die offizielle Legende `2/Sources/ch/000_Statusmarker_Legende_De_ch.tex`:

- **[K]** aus ξ hergeleitet und mit Prüfskript numerisch bestätigt.
- **[K|P<n>]** wie [K], bedingt auf die benannte Setzung P<n>.
- **[B]** algebraisch bewiesen.
- **[L]** zusätzlich zu [B] formal im Lean-4-Prüfkern bewiesen; die physikalische Zuordnung ist dadurch nicht automatisch bewiesen.
- **[S]** skizziert oder plausibel, aber noch nicht vollständig hergeleitet/geprüft.
- **[SETZUNG]** motivierte, nicht hergeleitete Modellannahme.
- **[Q]** aus externer Literatur übernommen und belegt.
- **[E]** etablierte Physik oder Mathematik.
- **[X]** widerlegt, ausgeschlossen oder im konkret benannten Test nicht tragfähig.

Die Abwesenheit einer Herleitung ist **[S]**, nicht [X]. Ein [X]-Befund gilt nur für die exakt formulierte Aussage, den geprüften Quellenumfang und die angegebenen Zusatzannahmen. Ein numerischer Vergleich wird nicht als [K] bezeichnet, wenn er nicht die offiziellen Voraussetzungen dieses Markers erfüllt.

## 3. Gemeinsamer geometrischer Ausgangspunkt

### 3.1 Zeit-Masse-Dualität

Die Zeit-Masse-Dualität wird im Korpus durch die reziproke Zuordnung von Masse und Zeitskala ausgedrückt. Für einen diskreten Rekursionsschritt mit Faktor K_n gilt:

\[
T_{n+1}=K_nT_n,\qquad m_{n+1}=\frac{m_n}{K_n}.
\]

Damit folgt unmittelbar

\[
m_{n+1}T_{n+1}=m_nT_n.
\]

Die Produktinvarianz ist [B], sofern die Schrittregeln als Voraussetzungen genommen werden. Die physikalische Bedeutung des konkreten Index n muss davon getrennt werden: interne Rekursionstiefe ist nicht automatisch kosmische Zeit, Weglänge oder Rotverschiebung.

### 3.2 Kompakte Torusgeometrie und diskrete Moden

Kompaktheit führt zu diskreten Wicklungs- bzw. Fouriermoden. Dok. 322 und A075 führen Modenoperatoren und interne Spektren; A020 markiert die grundlegenden Modellsetzungen. Für eine Kreisrichtung mit Periode P lautet die spektrale Kinematik

\[
\omega_n=\frac{2\pi n}{P},\qquad m_nc^2=\hbar\omega_n,
\]

wobei die zweite Beziehung eine KK-Identifikation ist und im jeweiligen Kontext eigens als Voraussetzung zu kennzeichnen ist. Bei zeitabhängigem P folgt dann bedingt

\[
\frac{m_n(t)}{m_{n,0}}=\frac{P_0}{P(t)},\qquad
\frac{|\dot\omega_n|}{\omega_n^2}=\frac{|\dot P|}{2\pi n}.
\]

Die Adiabatizitätsbedingung kann berechnet werden; sie wählt selbst keine Bewegungsgleichung für P(t). Dok. 312 gibt ein effektives Stabilisierungspotential, aber keine im Korpus vollständig festgelegte Modenträgheit und keine eindeutige kosmische Anregung. Die daraus ergänzte Bewegungsgleichung ist daher [B|bedingt auf das ergänzte kinetische Modell]; die vollständige dynamische Auswahl bleibt [S].

### 3.3 Projektor und makroskopische Quelle

Die Moden- und Projektorstruktur liefert diskrete interne Zustände. Für einen makroskopischen Quellterm braucht man zusätzlich Besetzungen, Koeffizienten, Randbedingungen und eine Abbildung von internen Toruskoordinaten auf makroskopische Ortskoordinaten. Dok. 322 enthält im geprüften Zusammenhang keine solche Abbildung auf eine Galaxienkoordinate r. A040 führt eine beschränkte Funktion f in einer konformen Metrik ein, legt f(r) aber nicht fest. Deshalb lässt sich aus „diskretes Modenspektrum vorhanden“ noch keine eindeutige kontinuierliche Galaxiendichte berechnen [S].

**Wichtige Trennung:** A142 benötigt eine Quelle; Dok. 322 liefert interne Moden. Dass diese Quelle aus einer bestimmten Modenbesetzung entstehen könnte, ist eine Forschungsbrücke, keine bereits bewiesene Identität.

## 4. A142, Dok. 389 und die Massenfeldgleichungen

### 4.1 A142 als Vorwärtsgleichung bei gegebener Quelle

In SI-Schreibweise kann die statische A142-Beziehung als

\[
\nabla^2m=\frac{4\pi G}{c^2}\rho\,m+\Lambda_Tm
\]

geschrieben werden, wobei die genaue Normierung und Torusausgleichsbedingung nach der konkreten Korpusfassung zu lesen sind. Für ein kompaktes Gebiet wird die Quelle-zu-Feld-Aufgabe als Eigenwertproblem dargestellt:

\[
\left[-\nabla^2+\frac{4\pi G}{c^2}\rho(\mathbf x)\right]m
=\lambda_0m,\qquad \Lambda_T=-\lambda_0.
\]

Unter den üblichen Voraussetzungen an glatte reelle Quelle, selbstadjungierten Operator und Randbedingungen ist das unterste Eigenprofil mathematisch wohldefiniert; bei geeigneter Positivität ist es positiv und bis auf Normierung ausgewählt. Das ist eine echte Vorwärtsgleichung [B, bedingt auf ρ und den Operatorbereich]. Sie bestimmt nicht, welche ρ für eine Galaxie oder den kosmologischen Hintergrund einzusetzen ist.

### 4.2 Unterschied zu Dok. 389

Dok. 389 verwendet in SI-Einheiten

\[
\nabla^2\ln m=\frac{4\pi G}{c^2}\rho.
\]

Die mathematische Identität

\[
\frac{\nabla^2m}{m}=\nabla^2\ln m+|\nabla\ln m|^2
\]

zeigt den exakten Unterschied. Falls beide Gleichungen dieselbe SI-Quelldichte und dasselbe m meinen, stimmen sie nur dann beide exakt, wenn \(|\nabla\ln m|^2=0\), also m räumlich konstant ist. Diese bedingte Konsequenz ist [B]. Ob die Korpusstellen verschiedene Dichten bezeichnen, eine Näherung bzw. unterschiedliche Regime verwenden oder eine Gleichung ergänzen sollen, ist [S].

Die Rechnung darf nicht in der falschen Form \((c^2-1)\nabla^2\ln m=|\nabla\ln m|^2\) geführt werden: Das wäre dimensionswidrig. Beide SI-Gleichungen haben bei gleicher Dichtedefinition den Faktor \(4\pi G/c^2\). Ebenso gilt für \(m=r^\epsilon\):

\[
\nabla^2\ln m=\frac{\epsilon}{r^2},\qquad
|\nabla\ln m|^2=\frac{\epsilon^2}{r^2},\qquad
\frac{\nabla^2m}{m}=\frac{\epsilon(1+\epsilon)}{r^2}.
\]

Die häufige Verwechslung des Laplace-Terms mit dem quadratischen Gradiententerm ist damit korrigiert.

### 4.3 Homogener Hintergrund versus inhomogene Quelle

Wird die A142-Hintergrundquelle mit einem homogenen Ausgleich so angesetzt, dass \(4\pi G\rho_0/c^2+\Lambda_T=0\), reduziert sich die Gleichung auf

\[
\nabla^2m=0.
\]

Auf einem kompakten zusammenhängenden flachen Torus folgt durch partielle Integration

\[
0=\int_{T^3}m\nabla^2m\,dV=-\int_{T^3}|\nabla m|^2\,dV,
\]

also m = konstant [B]. Der homogene Hintergrund allein erzeugt auf diesem Ansatz keinen räumlichen Massenlauf. Das schließt eine inhomogene Torusquelle oder einen zusätzlichen dynamischen Sektor nicht aus [S].

Bei einer vorgegebenen inhomogenen Quelle besitzt A142 dagegen ein nichttriviales Eigenprofil. Die Quelle-zu-Feld-Gleichung ist daher nicht „fehlend“; die Quellewahl und die Metrikabbildung bleiben offen.

## 5. Galaktische Massenprofile und Rotation

### 5.1 Rückwärtsableitung der flachen Kurve

Für eine kugelsymmetrische Kreisbahn mit flacher Geschwindigkeit v_f gilt

\[
a_r=-\frac{v_f^2}{r}.
\]

Mit der FFGFT-Beziehung \(\mathbf a=-c^2\nabla\ln m\) folgt

\[
\frac{d\ln m}{dr}=\frac{v_f^2}{c^2r},\qquad
m(r)=m_*\left(\frac r{r_*}\right)^\epsilon,
\qquad \epsilon=\frac{v_f^2}{c^2}.
\]

Setzt man dies in Dok. 389s Quellengleichung ein, ergibt sich

\[
\rho_{389}(r)=\frac{v_f^2}{4\pi Gr^2}.
\]

Für v_f = 200 km/s ist \(\epsilon\simeq4{,}45\times10^{-7}\). Über einen Radiusfaktor 100 variiert m damit nur um \(100^\epsilon\simeq1+2{,}05\times10^{-6}\). Das zeigt: Eine winzige logarithmische Massenänderung kann über ihren räumlichen Gradienten eine galaktische Beschleunigung tragen. Es ist aber eine Rückwärtsrekonstruktion aus der Zielkurve, keine unabhängige FFGFT-Quellevorhersage.

Für die A142-Gleichung ergibt dasselbe Massenprofil

\[
\rho_{142}(r)=(1+\epsilon)\rho_{389}(r).
\]

Die relative Differenz ist bei 200 km/s nur ungefähr \(4{,}45\times10^{-7}\), aber nicht exakt null. Numerische Nähe hebt den algebraischen Unterschied nicht auf.

### 5.2 Endlicher Kern und Singularitätsfrage

Als regularisiertes Prüfprofil setze man

\[
\ln\frac{m(r)}{m(0)}=\frac{\epsilon}{2}\ln\left(1+\frac{r^2}{r_c^2}\right).
\]

Dann liefert die Beschleunigungsbeziehung

\[
a_r=-\frac{v_f^2r}{r^2+r_c^2},\qquad
v_c^2(r)=\frac{v_f^2r^2}{r^2+r_c^2}.
\]

Für Dok. 389 folgt

\[
\rho_{389}(r)=\frac{v_f^2}{4\pi G}
\frac{r^2+3r_c^2}{(r^2+r_c^2)^2},\qquad
M_{389}(<r)=\frac{v_f^2r^3}{G(r^2+r_c^2)}.
\]

Im Zentrum sind m und ρ endlich; \(v_c\sim v_fr/r_c\). Außen gilt \(\rho\sim r^{-2}\), \(v_c\to v_f\). Für A142 erhält der Zähler zusätzlich \(\epsilon r^2\):

\[
\rho_{142}(r)=\frac{c^2\epsilon}{4\pi G}
\frac{3r_c^2+(1+\epsilon)r^2}{(r^2+r_c^2)^2}.
\]

Damit ist gezeigt, dass ein endlicher dichter Kern und annähernd flache Außenrotation mathematisch vereinbar sind. Daraus folgt nicht, dass die FFGFT den Kernradius, die Quelle oder den äußeren Übergang auswählt. Das Profil ist ein rekonstruierter Kandidat [B unter den angegebenen Feldgleichungen], keine Singularitätslösung aus erster Dynamik. Ein unendlich fortgesetztes \(r^{-2}\)-Profil hat

\[
M(<r)=4\pi\int_0^r\rho(r')r'^2dr'\propto r,
\]

also lineares, nicht logarithmisches Wachstum. Eine endliche Gesamtmasse verlangt außerhalb des beobachteten flachen Bereichs eine Profiländerung oder Abschließung [B]. Wie diese Abschließung aus Torus-/Knotendynamik entsteht, bleibt [S].

### 5.3 Lokale MOND-Grenze bei konstanter baryonischer Masse

Dok. 201/308 betrachtet den Operator

\[
\nabla\cdot\left[\mu\left(\frac{|\nabla\Phi|}{a_0}\right)\nabla\Phi\right]
=4\pi G\rho_b.
\]

Für stationäre Kugelsymmetrie und außerhalb einer konstanten baryonischen Gesamtmasse M_b liefert der Gaußsatz

\[
\mu(a/a_0)a=\frac{GM_b}{r^2}=a_N.
\]

Im Deep-MOND-Limes \(\mu(x)\to x\) folgt

\[
a=\frac{\sqrt{GM_ba_0}}{r},\qquad
v^4=GM_ba_0.
\]

Das ist eine vollständige algebraische Grenzableitung [B], ohne kosmische Expansion oder zeitabhängige Uhren. Mit dem im Prüfprotokoll verwendeten \(a_0=1{,}033\times10^{-10}\,\mathrm{m/s^2}\) und \(M_b=3{,}5\times10^8M_\odot\) erhält man etwa 46,8 km/s. Das ist eine bedingte Zahlenprüfung, keine Scheibenrotation einer konkreten Galaxie. Die Interpolationsfunktion \(\mu(x)=x/\sqrt{1+x^2}\) ist als Setzung zu behandeln, falls sie so verwendet wird.

Ein universeller Massenlauf allein verstärkt die Quelle nicht zwingend: Wenn \(M_b\propto m\) und die im Korpus diskutierte Kopplung \(G\propto1/m\) gleichzeitig gilt, bleibt GM_b invariant. Dann hängt eine zeitliche Änderung von \(v^4\) nur noch von einem möglichen Lauf von a_0 oder einer nichtuniversellen Kopplung ab. Der gemeinsame Lauf von a_0 mit dem lokalen Massenfeld ist nicht hinreichend festgelegt [S].

### 5.4 Was A040, A075 und Dok. 322 zur Quelle beitragen

- **A040:** setzt eine konforme Fraktalkorrektur \(g_{\mu\nu}=\eta_{\mu\nu}(1+\xi f)\); die konkrete Funktion f(r) wird nicht dynamisch bestimmt. Daher folgt daraus allein kein Galaxiendichteprofil.
- **A075:** liefert Feld-/Modenstruktur und geometrische Funktionen, lässt die vollständige Auswahl der maßgeblichen Funktionen offen.
- **Dok. 322:** liefert Torusmoden und Projektor, aber im geprüften Kontext keine Abbildung der internen Modenkoeffizienten auf ein makroskopisches \(\rho(r)\).
- **A142:** löst bei vorgegebener Quelle nach m. Es ersetzt keine Quellenauswahl.

Das ist die präzise galaktische Lücke: **Die Feldgleichung ist vorhanden; die unabhängige Quelleneingabe für die konkrete Galaxie wird nicht aus der Torusdynamik ausgewählt [S].**

## 6. NGC 3198: Quellen, Projektion und Vollkurvenrechnung

### 6.1 Externe Datengrundlage

Begeman (1987) enthält ein abgebildetes radiales H-I-Säulendichteprofil und die Ringneigungsregel. Begeman (1989), insbesondere Tabellen 2–3, gibt numerische Ringneigungen und ein numerisches H-I-Profil für NGC 3198 an. Für die beobachtete H-I-Säulendichte wird die Scheibendichte durch Multiplikation mit \(\cos i(R)\) rekonstruiert:

\[
\Sigma_{HI,\mathrm{disk}}(R)=\Sigma_{HI,\mathrm{obs}}(R)\cos i(R).
\]

Das ist nicht die gleiche Größe wie die stellare on-sky-Flächenhelligkeit. Die Gas- und Sternprojektion dürfen nicht mit derselben Korrektur verwechselt werden. Be89s Profil hat im Außenbereich Nord-Süd-Asymmetrie; die Radialtabelle enthält keine Fehlerwerte. Die numerische Tabelle macht ein Profilmodell ausführbar, aber ersetzt keine Neuanpassung des ursprünglichen H-I-Datenwürfels [S].

### 6.2 Gasprofil-Reproduktion

Das transkribierte H-I-Profil mit Ringintegration bis 11' ergibt bei 2,72 kpc pro Bogenminute

\[
M_{HI}=4{,}997\times10^9M_\odot,
\]

im Einklang mit Begemans veröffentlichtem \((5{,}0\pm0{,}2)\times10^9M_\odot\). Nach Umrechnung auf 13,8 Mpc erhält man \(10{,}770\times10^9M_\odot\), gegenüber SPARCs \(10{,}869\times10^9M_\odot\): Differenz rund -0,91 %. Die dünne achsensymmetrische Scheibenrechnung reproduziert an 28 geeigneten SPARC-Radien die Gasgeschwindigkeit mit RMS 1,04 km/s. Das prüft Transkription, Normierung und numerischen Potentialkern [B]; es bestätigt nicht Scheibendicke, Asymmetrie oder eine vollständige Datenwürfel-Likelihood.

### 6.3 Sternflächenhelligkeit und Geometrie

Für eine optisch dünne Scheibe mit intrinsischer Fläche A_disk und projizierter Fläche \(A_{sky}=A_{disk}\cos i\) gilt

\[
S_{obs}=\frac{L}{A_{sky}}=\frac{S_{disk}}{\cos i},\qquad
S_{face}=S_{obs}\cos i.
\]

Die geometrische Face-on-Korrektur ist damit Multiplikation mit cos i [B]. SPARC beschreibt die Photometric Profiles als on-sky-Werte ohne Neigungskorrektur; die Rotationskurven-Anleitung schreibt zugleich eine Division durch cos i. Bei identischer Definition der Himmelsflächenhelligkeit zeigt sich ein Quellenwiderspruch. Der geometrische Faktor ist geklärt; offen [S] bleibt, ob die SPARC-Anleitung eine andere Zwischenvariable meint oder einen Schreibfehler enthält. Die wörtliche Webformel wird deshalb nur als separater Sensitivitätszweig ausgewertet.

Für H-I gilt die obige Begeman-Regel; für Sterne gilt die optisch dünne Flächenhelligkeitsgeometrie. Ein pauschaler cos-Faktor auf beobachtete Geschwindigkeiten ist keine Neuprojektion der baryonischen Komponenten. Die vollständige Kette lautet Photometrie bzw. Gasprofil → Flächendichte → Potential/Poisson → Komponentenrotationen → MOND-artiger Operator → Vergleich mit deprojizierter Beobachtung.

### 6.4 43-Punkt-Fit und Entartung

Das Prüfskript verwendet die quadratische Dok.-308-Relation

\[
a=\sqrt{a_N^2+a_Na_0},\qquad
a_N=\frac{V_g^2+\Upsilon_*V_*^2}{R},
\]

und vergleicht 43 Radien. Die radiale Sternprofilform bleibt fest; profiliert werden globale \(\Upsilon_*\)-Normierung und eine gemeinsame Neigung zwischen 70° und 76° mit Priorzentrum 73° und Streuung 3°. Die tabellierten Geschwindigkeitsfehler enthalten die Neigungssystematik nicht.

| Modellzweig | Υ_* | i | χ²_data | RMS (km/s) | Einordnung |
|---|---:|---:|---:|---:|---|
| Geometrische Sternkorrektur, fest | 0,500 | 70,00° | 383,41 | 9,60 | Minimum am Rand des Suchbereichs |
| Wörtliche SPARC-Webformel, fest | 0,500 | 75,85° | 175,35 | 8,82 | Sensitivitätszweig |
| Geometrische Sternkorrektur, global profiliert | 0,715 | 76,00° | 172,26 | 8,74 | Bedingter Modellbestwert |
| Wörtliche SPARC-Webformel, global profiliert | 0,490 | 76,00° | 172,20 | 8,74 | Nahezu gleicher Fit |

Die Stern-Poisson-Abbildung ist linear in der Oberflächendichte. Bei festem Profil geht daher im vereinfachten Projektionsmodell primär das Produkt \(\Upsilon_*C(i)\) ein. Für \(C_{\cos}=\cos i/\cos73^\circ\) liegen die beiden profilierten Produkte bei i = 76° etwa bei 0,5916 und 0,5922. Die Rotationskurve trennt hier die globale M/L-Normierung und den globalen Projektionsfaktor nicht [B, für dieses Profilmodell]. Das macht \(\Upsilon_*=0{,}715\) nicht bedeutungslos: Es ist der bedingte Bestwert bei gewählter geometrischer Korrektur. Ob die Sternpopulation ihn stützt, ist [S] und erfordert ein begründetes M/L-Wahrscheinlichkeitsmodell.

Ein an dieselbe Kurve frei angepasstes \(\Upsilon_*(R)\) kann die Anpassung verbessern oder unverändert lassen [B], ist aber kein unabhängiger Test der Sternverteilung [X für diese enge Behauptung]. Ob ein unabhängig bestimmtes radiales Profil die Entartung aufhebt, bleibt [S]. Die Entartung darf nicht ohne Nachweis auf geänderte Profilformen oder eine echte Neuprojektion verallgemeinert werden.

Die genannten χ²-Werte enthalten keine vollständige Kovarianz aus Neigung, HI-Profilfehlern, Nord-Süd-Asymmetrie, Scheibendicke, Beam-Faltung oder Datenwürfel-Neuanpassung. Sie sind bedingte Profilvergleiche, kein formaler Ausschluss der Relation. Die Ergebnisse einschließlich 258 Vergleichszeilen stehen in `ngc3198_neigungsreprojektion_ergebnisse.csv`.

### 6.5 Reichweite der Galaxienprüfung

Ein früherer Ein-Punkt-Abgleich ergab für DDO 154 eine gute Übereinstimmung und für NGC 3198 eine größere Abweichung im selben niedrigen Beschleunigungsregime. Diese Ergebnisse prüften konkrete Eingaben und eine ausgewählte Radiusvorschrift; sie waren keine vollständigen Kurvenfits. Die spätere 43-Punkt-Rechnung erweitert den Vergleich, bleibt aber durch die oben benannten Systematiken und die festgehaltene Profilform begrenzt. Daraus folgt weder eine allgemeine Bestätigung noch eine allgemeine Widerlegung der FFGFT-Rotationsrelation [S für die übergreifende Aussage].

## 7. Kosmologische Projektion und Rotverschiebung

### 7.1 Distanzdefinition und lokaler Grenzfall

Dok. 026/280 verwendet die effektive Weglänge L_eff und Referenzdistanz d:

\[
z(d)=\frac{L_{eff}(d)-d}{d},\qquad
1+z=\frac{L_{eff}}{d},\qquad \Delta L=L_{eff}-d=dz.
\]

Diese Umformungen sind [B]. Der lokale lineare Grenzfall \(z\simeq H_0d/c=d/R_H\) verlangt daher

\[
\Delta L\simeq\frac{d^2}{R_H},\qquad
\frac{L_{eff}}d\simeq1+\frac d{R_H}.
\]

Bei dem im Protokoll verwendeten kalibrierten Wert \(H_0=66{,}82\,\mathrm{km\,s^{-1}\,Mpc^{-1}}\) ist \(R_H=c/H_0=4486{,}568\,\mathrm{Mpc}\). Dies ist eine Anforderung an eine lokale Feldrechnung, keine Bestimmung von H_0 aus erster FFGFT-Dynamik.

### 7.2 Rekursion, Masse und Projektionsindex

A050/Dok. 295 verwenden

\[
\xi_{n+1}=\xi_n(1-100\xi_n),\qquad K_n=1-100\xi_n,
\]

zusammen mit der Zeit-Masse-Dualität. Daraus folgt exakt

\[
m_{n+1}\xi_{n+1}=m_n\xi_n,\qquad
\frac{m_n}{m_0}=\frac{\xi_0}{\xi_n}.
\]

Das ist ein diskretes algebraisches Ergebnis [B], bedingt auf die Rekursion. Die Zahl 100 ist nach R167 eine motivierte [SETZUNG] mit dokumentierten Stützen. Asymptotisch ergeben sich \(D(n)\simeq\ln(1+n/75)\), \(\beta=2\pi D\), \(\rho=75+n\) und \(m/m_0\simeq\rho/75\simeq e^{\beta/(2\pi)}\). Die endliche Rekursion ist nicht exakt exponentiell: bei n = 1000 beträgt die Abweichung gegenüber der asymptotischen Form im protokollierten Vergleich rund 0,63 %.

Was nicht folgt, ist die physikalische Zuordnung n ↔ Beobachtungszeit η oder n ↔ Entfernung d. Ein diskretes internes Massenprofil ist daher ein neuer Zwischenschritt, noch keine messbare Funktion m(η) [S].

### 7.3 Getestete Projektionskandidaten

Eine einfache Identifikation der Spiralphase mit Entfernung führt auf \(1+z=e^{\beta/(2\pi)}\) und

\[
\frac{D_M}{D_H}=(1+z)\ln(1+z).
\]

Für die sechs DESI-AP-Punkte ergibt diese glatte Kandidatenform \(\chi^2=37{,}268/6\). Die exakte diskrete Rekursionsvariante liefert etwa 37,575/6. Am höchsten Messpunkt liegt der Kandidat bei ungefähr 4,006–4,010 gegenüber \(4{,}518\pm0{,}097\). [X] gilt für diese konkreten Phasen-/Radius-/AP-Abbildungen, nicht für die Rekursion insgesamt.

Dok. 404 verwendet den beobachtungsbasierten Parameter \(\kappa=2{,}10\pm0{,}05\) und sechs AP-Punkte. Das erzeugt ein nützliches Zielprofil für Konsistenztests, aber keine native FFGFT-Vorhersage, wenn κ oder die Friedmann-Übersetzung als Eingang verwendet werden. Die Einsetzung von \(\Omega_r\) oder CMB-abgeleiteten Friedmann-Dichten beantwortet deshalb nicht automatisch die FFGFT-interne statische Frage. Das Dossier führt solche Rechnungen nur als Vergleich oder bedingte Rekonstruktion.

Die unabhängige Chronometerprobe verwendet eine andere Observable. Für \(H(z)=H_0(1+z)\) ergaben 17 unkorrelierte Punkte beim profilierten Wert \(H_0=65{,}06\pm2{,}67\) einen Wert \(\chi^2=7{,}73/16\); mit der extern kalibrierten FFGFT-Skala \(H_0=66{,}82\) war \(\chi^2=8{,}16\). Mit den publizierten 15-Punkt-Moresco-Kovarianzvarianten ergaben sich bei Profilierung von H_0 \(\chi^2=7{,}746/14\), \(7{,}596/14\) und \(7{,}426/14\); beim festgehaltenen externen H_0 waren es 10,036, 9,016 und 9,327. Diese Werte zeigen, dass die getestete Form von diesen Chronometerdaten nicht verworfen wird; sie bestätigen sie nicht. Die Fehler sind breit, die Alters-/Populationssystematik bleibt relevant, und H_0 ist in einem Zweig extern kalibriert. Die Chronometerprobe behebt daher weder die AP-Projektionslücke noch liefert sie eine FFGFT-eigene Massenprofilgleichung.

### 7.4 A040-Weglänge, fraktale Geometrie und Beobachter

Für \(g_{\mu\nu}=\eta_{\mu\nu}(1+\xi f)\) ergibt die erste Ordnung entlang einer gegebenen Sichtlinie

\[
L_{AB}=d_{AB}+\frac{\xi}{2}\int_0^{d_{AB}}f(\mathbf x(s))\,ds+O(\xi^2),
\qquad z_{AB}=\frac{\xi}{2}\bar f_{AB}+O(\xi^2).
\]

Das berechnet die Wegwirkung, wenn f vorliegt. Homogenes f liefert einen distanzunabhängigen Anteil und erzeugt allein kein lokales Hubble-Gesetz. Für \(z\simeq d/R_H\) muss der Sichtlinienmittelwert im Nahbereich ungefähr \(\bar f(d)\simeq2d/(\xi R_H)\) anwachsen. Diese Steigung ist eine abgeleitete Profilanforderung, kein aus A040 bestimmtes Feld.

Die Finite-Elemente-Probe mit \(n(x,y)=1+\xi\sin(\pi x)\sin(2\pi y)\) zeigt eine geometrische Mehrlänge von \(\xi^2+O(\xi^4)\simeq1{,}7778\times10^{-8}\). Sie bestätigt für das ausdrücklich gesetzte Profil, dass eine Fermat-Geodäte länger als ihre Sehne sein kann und dass ein wellenlängenfreies Geometriefunktional achromatisch ist. Da das konkrete n(x,y) eine [SETZUNG] ist, ist dies keine FFGFT-Vorhersage für die absolute Rotverschiebung. Die FEM-Probe prüft Geometrie und Wellenlängenunabhängigkeit, nicht die unbekannte Quelle f.

Eine Linie kann aus Beobachtersicht als Endpunktprojektion gerade sein, während ihr innerer Weg feldgekrümmt bzw. fraktal strukturiert ist. Bei einer für alle Frequenzen identischen Metrik ist die Geometrie achromatisch; daraus folgt keine wellenlängenabhängige Ablenkung. Die Rotverschiebung bleibt eine getrennte Frage nach dem kumulativen Weg-/Massen-/Uhrmaßstab und dessen Beobachterzuordnung. Die Dokumente Dok. 280, 190, 392 und R174 sind dabei gemeinsam zu lesen: Eine reine Photonenergie-Abnahme ohne mitlaufende Uhren und Maßstäbe besteht nicht automatisch alle Lichtkurven-, Temperatur- und Tolman-Prüfungen.

## 8. Casimir- und Vakuumquellen

Die Casimir-Prüfung untersucht, ob ein Vakuumterm eine fehlende kosmologische Quelldichte liefern könnte. Der Casimir-Beitrag ist in den untersuchten Geometrien eine Rand-/Modenenergie und hängt von Randbedingungen, Abständen, Feldinhalt und Subtraktionsvorschrift ab. Ein solcher berechneter Beitrag ist nicht automatisch eine homogene kosmologische Quelle, noch bestimmt er ohne zusätzliche Zuordnung A142s ρ_0 oder den beobachteten Λ_obs.

Die vorhandene Rechnung in `massenlauf_casimir_quelle.py` ist deshalb als Prüfspur für Maßeinheiten, Vorzeichen und Größenordnung zu lesen; sie schließt weder die kosmologische Quellenauswahl noch die Projektionsregel. Aus dem geprüften Korpus lässt sich keine allgemeingültige Gleichung „Casimirenergie = ρ_0“ oder „Λ_T = Λ_obs“ ableiten [S]. Eine numerische Nähe unter einer festgelegten Geometrie bleibt bedingt und ersetzt diese Identifikation nicht.

## 9. Vergleich mit etablierten Grenzfällen und externer Literatur

### 9.1 Newtonscher und relativistischer Grenzfall

Der Grenzfall der schwachen Gravitation verlangt Übereinstimmung mit \(\nabla^2\Phi=4\pi G\rho\), den bekannten Licht-/Gezeitenwirkungen und den PPN-Referenztests. Diese Vergleichsgrößen sind etablierte Physik [E] und in `Pruefbericht.md` samt Quellen behandelt. A142 und Dok. 389 liefern unterschiedliche Kandidaten für die Massenfeldkopplung; ihre exakte Zusammenführung ist wegen des Gradiententerms nicht automatisch gewährleistet. Eine vollständige Ableitung des Tensorsektors und der ART-Krümmungsdynamik aus derselben flachen Wirkung ist nicht durch die lokale Galaxienrechnung bewiesen [S].

### 9.2 Quantenmechanischer Grenzfall und Lagrange-Form

`Gemeinsame_Wirkung.md` formuliert eine reduzierte Wirkung für reelle Materiefluktuationen χ, zwei transversal-spurfreie Tensoramplituden h und ein mittelwertfreies Newtonpotential Φ. Die verwendeten Räume und Randbedingungen sind als [SETZUNG] angegeben. Variation führt für diese Wirkung zu den entsprechenden linearen Feldgleichungen [B, bedingt auf die Wirkung und Variationsklasse]. Das belegt, dass ein gemeinsamer Wirkungsrahmen mathematisch formulierbar ist.

Es beweist nicht, dass diese reduzierte Wirkung bereits die native FFGFT-Wirkung ist, dass ihr Tensorsektor aus der vollständigen Torusprojektion folgt oder dass die darin verwendeten Kopplungen einzigartig ausgewählt sind. Amplituden-Phasen-Trennung, Quantisierung und Gravitation werden daher in den Realisierungsdokumenten nach ihrem genauen Status geführt. Wo eine Feldaufteilung oder ein Kopplungsterm eingesetzt wird, ist er als Setzung bzw. bedingte Ableitung zu markieren, nicht als abschließende Vereinheitlichung.

### 9.3 Vergleich mit ΛCDM-Halos

Externe Literatur zeigt, dass NFW eine empirische Näherung an in N-Körper-Simulationen entstehende Halo-Profile ist und Simulationen statistische Halo-Beziehungen wie Masse-Konzentration liefern [Q]. Das ist eine statistische Vorwärtsmodellierung des Halo-Sektors, kein exakter erster-Prinzipien-Fit jedes individuellen Halos. Studien zu SPARC finden je nach Profilfamilie und Behandlung von M/L, Distanz und Neigung unterschiedliche Anpassungsgüten; kernige Modelle passen in Li et al. (2020) für deren Stichprobe im Allgemeinen besser als cuspy NFW-Profile [Q, begrenzt auf diese Analyse].

Ein 2026er Preprint berichtet einen Medianoffset von 0,24 dex und einen hohen Anteil >2σ für seine Stichprobe; das bleibt Resultat dieses Preprints, nicht etablierter Konsens [Q für den Preprint-Befund; [S] für eine Verallgemeinerung]. Gaia-DR3-Arbeiten und schwache-Linsen-Analysen sind jeweils auf die konkrete Datenauswahl und Modellimplementierung begrenzt. Die Arbeit von Mistele et al. und die 2026er Analyse von Meduri & Desai markieren eine laufende Debatte, keine pauschale Widerlegung des ΛCDM-Modells.

Der methodisch faire Unterschied lautet: ΛCDM besitzt simulationsgestützte statistische Vorhersagen für dunkle Halos. Diese Vorhersage allein legt das baryonische Sternprofil nicht fest. Die hier geprüfte FFGFT-Rechnung verwendet eine feste stellare Profilform und passt nur globale Normierung und Neigung; sie hat kein freies radiales Sternprofil gefittet. A142s allgemeine Quelle ist nicht automatisch identisch mit der Sternendichte. Eine unabhängige FFGFT-Quellenauswahl wurde im geprüften Umfang nicht gefunden [S].

## 10. Neue Zusammenhänge, die aus den Prüfungen folgen

### 10.1 Diskrete Rekursion ist ein Massenprofil, aber keine Beobachtungsprojektion

Die Kombination aus A050/Dok. 295 und Zeit-Masse-Dualität liefert exakt \(m_n\xi_n=\mathrm{const}\). Damit ist ein Teil des Massenlaufs bereits algebraisch geschlossen. Der Index n bleibt jedoch intern. Die physikalische Zuordnung n → η → d ist eine separate Gleichung. Das erklärt präzise, warum „die Theorie enthält bereits eine Massenrekursion“ und „die Theorie liefert noch keine beobachtbare Rotverschiebungskurve“ gleichzeitig wahr sein können.

### 10.2 A142 und Dok. 389 sagen fast gleiche, aber nicht identische Rückwärtsquellen voraus

Für ein aus einer flachen Zielkurve rekonstruiertes Profil gilt \(\rho_{142}/\rho_{389}=1+v_f^2/c^2\). Die numerische Nähe entsteht, weil galaktische Geschwindigkeiten klein gegen c sind. Sie ist kein Beweis, dass beide Feldgleichungen dieselbe Quelle definieren. Dieser Zusammenhang trennt den praktischen Kurvenvergleich von der exakten Korpus-Konsistenzfrage.

### 10.3 Zentrum und Außenprofil widersprechen sich nicht, wenn m und ρ unterschieden werden

Im endlichen Kern kann die Quelldichte maximal und die lokale Uhrperiode am stärksten verlangsamt sein, während das Moden-Massenmaß m radial leicht zunimmt. Der vermeintliche Widerspruch entstand aus einer Gleichsetzung zweier verschiedener Größen: m ist nicht die Quellendichte ρ. Die Vorzeichenrelation folgt aus \(\mathbf a=-c^2\nabla\ln m\) und der nach innen gerichteten Beschleunigung; die Dichte folgt erst aus der jeweiligen Feldgleichung. Die Rückwärtsrechnung ist algebraisch konsistent, aber der dynamische Ursprung dieses Profils bleibt [S].

### 10.4 Der Fit identifiziert eine Kombination, keine getrennten physikalischen Ursachen

Bei linearer Poisson-Neuberechnung und fester Profilform hängen stellare Komponentengeschwindigkeiten von \(\Upsilon_*C(i)\) ab. Nahezu identische Werte dieses Produkts erklären, warum zwei entgegengesetzte stellare Korrekturzweige mit unterschiedlichen Υ_* praktisch denselben Kurvenfit erzeugen. Das ist eine Identifizierbarkeitsaussage über dieses Modell, kein genereller Satz über jede Galaxienanpassung.

### 10.5 Geometrische Wegverlängerung und spektrale Rotverschiebung sind getrennte Observablen

Die FEM-Geodäte kann geometrisch länger sein und zugleich achromatisch. Der Rotverschiebungswert erfordert zusätzlich, dass die Weg-/Geometriegröße in eine Relation zwischen Emissions- und Empfangsfrequenz, Uhren und Maßstäben übersetzt wird. Die Annahme „fraktaler Raum“ beantwortet deshalb nicht allein die quantitative Frage nach z(d), schließt aber innerhalb eines wellenlängenfreien Metrikansatzes chromatische Ablenkung aus.

### 10.6 Lücken haben verschiedene mathematische Orte

Galaktisch fehlen im Wesentlichen Quelle und Torus-zu-Raum-Abbildung. Kosmologisch fehlen Quelle, Massen-/Zeitprofil und darüber hinaus die Zuordnung des Torus-Ausgleichsterms zum beobachteten kosmologischen Parameter samt Vorzeichenregel. Eine einzige pauschale „fehlende Gleichung“ wäre daher nicht präzise genug.

## 11. Reproduzierbarkeit: Prüfprogramme und Datensätze

Die Dateien liegen im selben Verzeichnis wie dieses Dokument, `2/python/Dok405_Skripte/`. Vor einer späteren Wiederholung ist die lokale Laufzeitumgebung gemäß Repository-Anweisungen einzurichten; die nachstehende Liste behauptet nicht, dass alle Skripte in diesem Turn erneut gestartet wurden.

| Datei | Zweck |
|---|---|
| `massenlauf_projektionspruefung.py` | Diskrete/Spiral-Projektion gegen DESI-AP-Kandidaten |
| `massenlauf_massprofil_rekursion.py` | Vergleich exakter Rekursion und asymptotischem Massenprofil |
| `massenlauf_distanzdefinition.py` | Lokale Distanz- und Wegüberschussnormierung |
| `massenlauf_feldgleichung.py` | A142-Feldgleichungs- und Grenzfallrechnungen |
| `massenlauf_torus_quellen_probe.py` | Periodische Torusquelle und Fouriermoden-Probe |
| `massenlauf_adiabatischer_modenlauf.py` | Adiabatische KK-Periodenkinematik |
| `massenlauf_modulus_dynamik.py` | Bedingte Modulusbewegung aus Dok. 312 mit deklarierter Trägheitssetzung |
| `geometrische_wegverlaengerung_probe.py` | FEM-Geodäte und geometrischer Längenüberschuss für gesetztes Profil |
| `massenlauf_chronometer_probe.py` | Chronometer-Stichproben und Kovarianzvarianten |
| `massenlauf_lambda_konsistenz.py` | Bedingter Vergleich mit flachem Materie-Λ-Referenzprofil |
| `massenlauf_casimir_quelle.py` | Casimir-/Vakuumquellen-Prüfung |
| `mond_konstante_baryonen.py` | Kugelsymmetrische Deep-MOND-Grenze |
| `mond_massenlauf_konsistenz.py` | Konsequenz eines mitlaufenden Massen- und G-Faktors |
| `mond_radiales_massenprofil.py` | Rückwärtsprofil aus flacher Rotationskurve |
| `mond_feldprofil_rekonstruktion.py` | Endlicher Kern, Quellendichte und Rotationskurve |
| `mond_a142_vs_dok389.py` | Symbolische/numerische Gegenprüfung der beiden Quellenkopplungen |
| `mond_gemeinsame_quelle_ode.py` | Gemeinsame Quellen-ODE und Vergleich der getrennten Lösungen |
| `mond_lambda_crosslink.py` | Kosmologische Ausgleichs-/Projektionsgrößenvergleich |
| `massenlauf_dok308_empirischer_abgleich.py` | Frühere Einzelpunkt-/Galaxienvergleichsrechnungen |
| `begeman1989_hi_neigungscheck.py` | Tabellenprofil, Ringneigung und H-I-Säulendichteumrechnung |
| `ngc3198_neigungsreprojektion.py` | 43-Punkt-Modellvergleich unter gemeinsamer Neigungsvariation |
| `ngc3198_begeman1989_hi.csv` | Transkribiertes Begeman-H-I-Profil und Datenbasis |
| `ngc3198_neigungsreprojektion_ergebnisse.csv` | Residuen und Ergebnistabelle der Neigungszweige |
| `sparc_dok308_quadratur.py` | Numerischer Vergleich der Dok.-308-Interpolationsvarianten |

Die zentralen Ableitungstabellen sind absichtlich im Prüfprotokoll belassen, damit dieses Dossier als Überblick lesbar bleibt und die Rechenjournale ihre Detailfunktion behalten. Die Quellenprüfung ist in `Quellenpruefung.md` dokumentiert. Die grundlegende FFGFT-Statuslegende ist in `2/Sources/ch/000_Statusmarker_Legende_De_ch.tex` verbindlich.

## 12. Literatur und Quellen

### FFGFT-Korpus

Die nachfolgenden Nummern verweisen auf das Repository `2/Sources/ch/` bzw. `A_Serie_Export/Sources/ch/`. Maßgebliche Stellen für dieses Dossier sind A020 (Grundsetzungen), A040 (konforme/fraktale Metrik), A050 (Skalenrekursion), A075 (Feld- und Modenoperator), A142 (Gravitation/Lagrange und Massenfeld), Dok. 026/280 (Weglänge), Dok. 190 (Korrekturregister), Dok. 201/308 (lokale Beschleunigungsrelation), Dok. 295 (Spiral-/Rekursionsprojektion), Dok. 312 (Torusstabilisierung), Dok. 322 (Torusspektrum), Dok. 327 (Selbstadjungiertheit), Dok. 350/384 (G-Kopplung und Massenlauf), Dok. 389 (logarithmische Massenfeldgleichung), Dok. 392 (kosmologische Massenlesart und Tests), Dok. 398 (Dichtebegriff), Dok. 403 (A142-Ausarbeitung) und Dok. 404 (DESI-Zielvergleich). Für die präzisen Zeilen- und Abschnittsverweise siehe `Quellenpruefung.md` und `Massenlauf_Projektionspruefung.md`.

### Externe Daten und Literatur

- Begeman, K. G. (1987), *HI Rotation Curves of Spiral Galaxies*, Dissertation, Kapitel 4, insbesondere H-I-Oberflächendichte und Ringneigung: <https://pure.rug.nl/ws/portalfiles/portal/3212065/c4.pdf>.
- Begeman, K. G. (1989), *A&A* 223, 47–60, NGC 3198, Tabellen 2–4: <https://sites.ualberta.ca/~pogosyan/teaching/ASTRO_322/WINTER_2008/Begeman1989A%2BA...223...47B.pdf>.
- SPARC-Datensatz und Tabellen: <https://astroweb.cwru.edu/SPARC/>; Katalog <https://astroweb.cwru.edu/SPARC/SPARC_Lelli2016c.mrt>; Newtonsche Massenmodelle <https://astroweb.cwru.edu/SPARC/MassModels_Lelli2016c.mrt>.
- Lelli et al. (2016), SPARC-Massmodelle und Fehlerbudget, *AJ* 152, 157: <https://iopscience.iop.org/article/10.3847/0004-6256/152/6/157>.
- SPARC/MOND-Auswertungsanleitung zur Neigungs- und Photometriekorrektur: <https://astroweb.case.edu/ssm/mond/mondprocedure.html>.
- Sofue (2018), geometrische Face-on-Korrektur äußerer Scheibenflächenhelligkeit: <https://academic.oup.com/pasj/article/70/2/31/4969740>.
- Navarro, Frenk & White (1997), numerische Haloform: <https://arxiv.org/abs/astro-ph/9611107>.
- Li et al. (2020), SPARC-Haloprofilvergleich: <https://doi.org/10.3847/1538-4365/ab700e>.
- Da Silva (2026), Preprint zur Konzentrationsbeziehung: <https://arxiv.org/abs/2610.05871>.
- Beordo et al. (2024), Gaia-DR3-Auswahl und MOND/ΛCDM-Vergleich: <https://arxiv.org/abs/2407.12482>.
- Mistele et al. (2024), gestapelte schwache Linsen: <https://astroweb.case.edu/ssm/papers/Mistele_2024_ApJL_969_L3.pdf>.
- Meduri & Desai (2026), Linsenprofile und baryonische Massenbereiche: <https://www.sciencedirect.com/science/article/pii/S221268642600244X>.

Externe Resultate sind [Q] und jeweils auf die konkrete Arbeit, Stichprobe und Modellwahl beschränkt. Sie sind weder FFGFT-Korpusbefunde noch pauschale Verifikationen einer Theorie.

## 13. Offene Aufgaben, präzise formuliert

Die folgenden Punkte bleiben nach den dokumentierten Prüfungen [S]. Sie sind getrennt aufgeführt, weil sie unterschiedliche Gleichungen oder Daten erfordern.

1. **Galaktische Quelle:** Welche FFGFT-Regel wählt die Quelldichte \(\rho(\mathbf x)\) für eine konkrete Galaxie aus Torusmoden, Knotenbesetzungen oder Materiefeldern aus?
2. **A142/Dok. 389:** Bezeichnen beide ρ-Symbole denselben Quellenbegriff? Falls ja, welche Gleichung ist fundamental bzw. wie wird der Gradiententerm behandelt? Falls nein, welche physikalischen Dichten meinen sie?
3. **Torus-zu-Raum-Projektion:** Wie werden interne Koordinaten, Modenkoeffizienten und Rekursionstiefe auf makroskopischen Radius bzw. Beobachterweg abgebildet?
4. **Kosmologische Quelle:** Wie wird eine unabhängige ρ_0 bestimmt, ohne eine Standardkosmologie als versteckte Eingabe zu importieren?
5. **Kosmologische Vorzeichen- und Projektionsregel:** Wie wird A142s \(\Lambda_T=-\lambda_0\) auf \(\Lambda_{obs}>0\) abgebildet, falls es dieselbe Observable sein soll?
6. **Rotverschiebungsprofil:** Welche Bewegungsgleichung aus einer FFGFT-Wirkung wählt \(m(\eta)\), und welche physikalische Abbildung verknüpft Rekursionsindex, konforme Zeit und beobachtete Distanz?
7. **Mehrskalenmetrik:** Welches räumliche Feld f(x) erzeugt den erforderlichen Sichtlinienmittelwert und wie wird die A040-Näherung im Hochrotverschiebungsbereich nichtlinear vervollständigt?
8. **Gas- und Sternsystematik:** Für eine formale NGC-3198-Likelihood werden Datenwürfel, HI-Profilfehler, Nord-Süd-Asymmetrie, Scheibendicke, Beam-Faltung, Neigungskovarianz und M/L-Prior benötigt.
9. **Dynamischer Tensorsektor:** Welche native Wirkung liefert gleichzeitig Modenspektrum, Tensorpropagator, Quellregel und UV-Dynamik, ohne diese Sektoren unabhängig einzusetzen?
10. **Renormierung/Singularitäten:** Die Kernregularisierung zeigt mathematische Endlichkeit im gewählten Profil. Eine dynamisch begründete Kernskala, globale Massenschließung und UV-Vervollständigung sind dadurch nicht bewiesen.

Keine dieser offenen Fragen wird durch ein frei angepasstes Profil automatisch gelöst. Ein Fit kann Parameter beschränken; er ersetzt keine unabhängige Vorwärtsregel.

## 14. Schlussfolgerung

Die Prüfungen haben nicht „keine Ergebnisse“ geliefert. Sie haben drei unterschiedliche Arten von Fortschritt erbracht:

1. **Geschlossene Rechnungen:** exakte Rekursionsinvariante, A142-Eigenwertabbildung bei gegebener Quelle, lokale Deep-MOND-Grenze, rückwärts rekonstruiertes endliches Kernprofil, algebraischer Vergleich A142/Dok. 389 und geometrische Gas-/Sternprojektionen.
2. **Numerisch überprüfte Datenspuren:** H-I-Massenintegration und Gasgeschwindigkeit für NGC 3198, 43-Punkt-Rotationskurvenzweige, Chronometer- und AP-Kandidatentests sowie FEM-Weglängenprobe unter ausdrücklich genannten Zusatzannahmen.
3. **Klar identifizierte Grenzen:** Quelle und Projektionsregel sind nicht überall ausgewählt; einfache Kandidaten können am DESI-Test scheitern; Näherungs-, Datensatz- und Fehlerbudgetgrenzen sind sichtbar gemacht.

Damit ist die Leitfrage vorläufig, aber belastbar beantwortet: Die FFGFT stellt Gravitation und Quantenmechanik in einen gemeinsamen geometrischen Rahmen und enthält bereits mathematische Verbindungen zwischen kompakter Geometrie, Moden, Masse und Feldgleichungen. Die Prüfungen zeigen jedoch nicht, dass alle beobachteten Quellen und Dynamiken aus einer einzigen vollständig spezifizierten Wirkung eindeutig folgen. Es handelt sich also weder um eine bloß nachträgliche Vereinigung noch um eine bereits geschlossene Quantengravitation. Der präzise gegenwärtige Stand lautet: **gemeinsame Struktur vorhanden; einzelne Vorwärtsgleichungen vorhanden; Auswahl von Quellen, Modenprofilen und Beobachtungsprojektionen teilweise offen [S].**

## 15. Änderungs- und Prüfhinweis

Dieses Dossier ist ein neues, ergänzendes Dokument. Die Quelltexte, Dok. 401 und sonstige bestehende Korpusdokumente werden dadurch nicht geändert. Die Detailaufzeichnungen bleiben in `Massenlauf_Projektionspruefung.md` und `Quellenpruefung.md`; die Begleitskripte und CSV-Dateien dienen der Reproduktion. Die in diesem Text genannten Zahlen sind aus den vorhandenen Prüfprotokollen übernommen und nicht sämtlich in dieser Erstellungssitzung erneut ausgeführt worden.
