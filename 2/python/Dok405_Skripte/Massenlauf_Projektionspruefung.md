# Massenlauf als kosmologische Projektion

**Ergänzende Rechnung zum Forschungsbeitrag Quantengravitation**  
Stand: 13. Dezember 2026

## Ergebnis in einem Satz

Die Massenlesart liefert eine konsistente Sprache für den kosmischen Hintergrund: Mit (a=m/m_0) wird die flache Friedmann-Geometrie in konformer Zeit exakt als statischer Rahmen mit laufenden Maßstäben dargestellt. Aus dem Korpus folgt aber noch keine unabhängige Torus- oder Hilbertraum-Dynamik für (m(\theta)). Die hier berechnete Funktion ist daher eine aus dem DESI-Zielverlauf zurückgerechnete **Zielkurve**, keine native FFGFT-Vorhersage.

## Korpusgrundlage und Status

- **[B] Darstellungsgleichheit:** Dok. 392 setzt in der vollen Massenlesart (a=m/m_0) und (1+z=a_0/a). Für (a_0=1) folgt
  \[
  \frac{m(z)}{m_0}=a(z)=\frac{1}{1+z}.
  \]
  Ein flaches Friedmann-Modell und die entsprechende Massenlesart sind in konformer Zeit dieselbe konform flache Geometrie, in verschiedenen Variablen.
- **[K] Beobachtungsziel:** Dok. 404 berichtet für den DESI-DR2-Vergleich des dimensionslosen Verhältnisses (D_M/D_H) den Wert \(\kappa=2{,}10\pm0{,}05\), mit \(\chi^2=6{,}0\) für sechs Punkte. Das im Dokument benutzte Materie-\Lambda-Template ist
  \[
  E_\kappa(z)=\frac{H(z)}{H_0}
  =\sqrt{\left(1-\frac{\kappa}{3}\right)(1+z)^3+\frac{\kappa}{3}}.
  \]
  Diese Form parametrisiert den beobachteten Zielverlauf; sie ist keine Herleitung aus dem Torus.
- **[B] Phasenbezug in der ausgerollten Darstellung:** Mit \(\theta-\theta_0=H_0(\eta-\eta_0)=\chi/R_H\), \(R_H=c/H_0\), und der flachen radialen Lichtwegbeziehung folgt bedingt
  \[
  \frac{d\theta}{dz}=\frac{1}{E_\kappa(z)},\qquad
  \theta(z)-\theta_0=\int_0^z\frac{du}{E_\kappa(u)}.
  \]
  Die Identifikation dieses projizierten Phasenparameters mit einer intrinsischen Toruskoordinate ist damit noch nicht bewiesen.

Die Korpusstellen dazu sind A060 (kompakte Zeitrichtung und diskrete Zeitmoden), A070/A075 (Hilbertraum und Modenoperator), A090 (Projektionskette), Dok. 295 (Skalenrekursion und Log-Spirale), Dok. 313 (Zeitzyklus und importierte \(z\)-zu-\(\chi\)-Abbildung), Dok. 392 (Massenlesart), Dok. 404 (DESI/AP-Test) und Dok. 190, insbesondere R98, R153 und R179.

## Rückrechnung des Massenprofils

Aus \(a=m/m_0=1/(1+z)\) und \(dz/d\theta=E_\kappa(z)\) erhält man unmittelbar
\[
\boxed{\frac{m(\theta)}{m_0}=\frac{1}{1+z(\theta)}}
\]
mit der impliziten Funktion \(z(\theta)\) aus dem obigen Integral. Die Ableitungen lauten
\[
\frac{1}{m_0}\frac{dm}{d\theta}=-\frac{E_\kappa(z)}{(1+z)^2},
\]
\[
\left.\frac{1}{m_0}\frac{dm}{d\theta}\right|_0=-1,
\qquad
\left.\frac{1}{m_0}\frac{d^2m}{d\theta^2}\right|_0=\frac{1+\kappa}{2}.
\]
Für \(\kappa=2{,}10\) ergibt sich daher die lokale Entwicklung
\[
\frac{m}{m_0}=1-\Delta\theta+0{,}775\,(\Delta\theta)^2+O((\Delta\theta)^3).
\]
Zum Vergleich liefert das reine Exponentialgesetz \(1+z=e^{\Delta\theta}\) dagegen \(m/m_0=e^{-\Delta\theta}=1-\Delta\theta+0{,}5(\Delta\theta)^2+\cdots\). Die lineare Steigung stimmt überein; die Krümmung des Profils unterscheidet sich bereits in zweiter Ordnung. Dok. 392 schließt die reine Exponentialform mit dem AP-Test aus **[X]**.

## Numerische Werte der Zielkurve

Numerische Quadratur der Phasenabbildung für \(\kappa=2{,}10\) liefert:

| (z) | \(\Delta\theta=\int_0^z du/E_\kappa(u)\) | \(m/m_0=1/(1+z)\) | \((1/m_0)dm/d\theta\) |
|---:|---:|---:|---:|
| 0,510 | 0,449 | 0,6623 | −0,577 |
| 0,706 | 0,589 | 0,5862 | −0,508 |
| 0,934 | 0,733 | 0,5171 | −0,453 |
| 1,321 | 0,938 | 0,4308 | −0,392 |
| 1,484 | 1,012 | 0,4026 | −0,373 |
| 2,330 | 1,313 | 0,3003 | −0,309 |

Die Einheiten sind konsistent: \(\theta\), \(z\), \(E_\kappa\) und \(m/m_0\) sind dimensionslos; \(dm/d\theta\) hat die Einheit von Masse. Die Normierung \(m(0)=m_0\) und die heutige dimensionslose Steigung \(-1\) folgen aus der Wahl \(\theta=H_0\Delta\eta\), nicht aus einer absoluten Skala.

## Was die Rechnung aussagt — und was nicht

1. **[B] Der Massenlauf kann die kosmische Hintergrundentwicklung darstellen.** In der flachen kosmologischen Massenlesart entsteht die Hintergrundkurve nicht durch zusätzliche räumliche Krümmung: Gemeinsame Änderung von Uhren und Maßstäben ergibt die konform flache Darstellung. Das ist die in Dok. 392 gezeigte Äquivalenz.
2. **[K] Der beobachtungsgeforderte Verlauf ist nicht linear und nicht rein exponentiell.** Das lässt sich an der DESI-Zielkurve und schon an der zweiten Ableitung erkennen.
3. **[S] Die native Dynamik fehlt weiterhin.** A060/A070 liefern diskrete Moden und einen Spektraloperator. Sie geben in den geprüften Stellen keine Gleichung, die ein kosmisches gemeinsames Hüllprofil der Modenmassen (m_i(\theta)=a(\theta)m_i(\theta_0)) aus dem statischen Torusoperator auswählt. A030 warnt außerdem, dass die Zuordnung eines diskreten Eigenwerts zur physikalischen Masse eine physikalische Behauptung bleibt.
4. **[S] Dok. 313 schließt diese Lücke nicht:** Das dortige Skript setzt (m(z)/m_0=1/(1+z)), berechnet \(\theta=\chi/R_H\) aber mit importierten Planck-\(\Lambda\)CDM-Parametern. Es prüft die Konsistenz des angenommenen Massenlaufs mit einer extern gelieferten Wegabbildung; es leitet die Wegabbildung nicht aus dem FFGFT-Torus ab.
5. **[B]/[S] Periodizität braucht eine zusätzliche Schließungsregel.** Der DESI-Zielabschnitt ist monoton fallend. Eine glatte Funktion auf einem vollständigen Kreis kann nicht überall monoton sein. Dok. 404 zeigt zudem, dass die spezielle Spiegelungssymmetrie um den Antipoden \(m'(0)=0\) erzwingt und deshalb nicht den heutigen Verlauf mit nichtverschwindender Steigung liefert. Eine andere Schließung oder die nichtperiodische Log-Spiral-Variante aus Dok. 295 wäre eine zusätzliche Auswahl; der Korpus führt die Fälle nicht als bereits vereinheitlichte Herleitung.
6. **[S] Die fraktale Korrektur ist nicht automatisch der gesamte Massenlauf.** Dok. 392 weist ihr in der kosmischen Lesart nicht die Rolle des alleinigen Rotverschiebungsmechanismus zu; Dok. 313 behandelt sie als Wegkorrektur. Ob die A040-Metrikkorrektur und der globale Massenfaktor multiplizieren, dieselbe konforme Skalierung parametrisieren oder auf unterschiedlichen Projektionsstufen wirken, wird in den geprüften Quellen nicht eindeutig identifiziert. Diese Gleichsetzung darf daher nicht in die Formel hineingesteckt werden.

## Konkrete offene Gleichung

Für eine native Herleitung muss aus dem Torus- und Hilbertraumsektor mindestens eine Evolutions- oder Projektionsgleichung folgen, zum Beispiel
\[
\mathcal D_{T^4,\,\mathrm{proj}}[\Psi](\theta)=0,
\qquad
\Psi(\theta)=a(\theta)\,\Psi_0(\theta),
\]
deren Spektral-/Projektionsdaten (a(\theta)) bestimmen, ohne \(E_\kappa(z)\), \(D_M/D_H\) oder die DESI-Massen-Zuordnung als Eingabe zu verwenden. Anschließend wäre die aus der Lösung gewonnene AP-Kurve mit DESI zu vergleichen. Bis dahin ist die oben bestimmte Kurve **[K] Rekonstruktion aus Beobachtungsziel und Massenlesart**, nicht **[K] Vorhersage aus der FFGFT-Grundgeometrie**.

## Reproduzierbarkeit

### Kandidat aus der Dok.-295-Rekursion: geprüft, aber keine Schließung

Dok. 295 liefert zusätzlich \(\xi_{n+1}=\xi_n(1-100\xi_n)\), \(d_n=100\xi_n\) und den kumulierten Windungswinkel \(\beta_n=2\pi\sum_{j<n}d_j\). Um daraus eine kosmische Massenkurve zu machen, prüfe ich die einfachste Zuordnung
\[
1+z=\frac{\rho}{75}=1+\frac{n}{75},\qquad
\theta=\beta,
\]
also (m/m_0=75/(n+75)). **Beide Identifikationen sind [S]**: Dok. 295 weist die Spirale nach, aber nicht, dass ihr Radius die kosmologische Rotverschiebung ist oder ihr Winkel dem projizierten Lichtweg entspricht. Diese Kandidatenwahl ist deshalb ein Belastungstest, keine Vorhersage.

Mit der phasenweisen AP-Definition \(D_M/D_H=\theta/(d\theta/dz)\) und linearer Interpolation der diskreten Defektschritte ergibt die exakte Rekursion für die sechs DESI-Punkte \(\chi^2\approx37{,}58\) (diagonale Fehler). Das ist praktisch dieselbe schlechte Anpassung wie die glatte Exponentialform in Dok. 392 (\(\chi^2=37{,}3\)); der Unterschied ist kleiner als die Verfahrensabhängigkeit einer kontinuierlichen Ableitung aus einer diskreten Rekursion. Die Werte und Berechnung stehen im Begleitskript. **[X]** verworfen ist damit nur diese naheliegende Radius-/Winkel-Projektion. Die Rekursion selbst und andere Projektionsregeln sind dadurch nicht widerlegt.

Das Ergebnis erklärt, weshalb die bloße Ergänzung „Massenlauf statt Wegkorrektur“ die Lücke nicht automatisch schließt: Die Rekursion legt eine Skalenentwicklung fest; sie wählt weder die kosmologische Zuordnung der Rekursionsstufe (n) noch die Abbildung von Spiralphase auf Beobachterdistanz.

Das Begleitskript `massenlauf_projektionspruefung.py` benötigt nur Python 3 und die Standardbibliothek. Es setzt die berichtete \(\kappa\)-Form ein, führt die Quadratur mit zusammengesetzter Simpson-Regel aus und berechnet die Tabellen sowie die Rekursionsprobe. Es liest keine externen Dateien und verändert den Korpus nicht.

## Algebraische Prüfung des eingefügten Wirkungsansatzes

Der zusätzliche Vorschlag verwendet (W(\theta)=\sqrt{1+\xi f(\theta)}) als gemeinsamen Vorfaktor für kinetischen und potentiellen Term. Das folgt **nicht** aus der in A040 gesetzten Metrik. Für die eindimensionale Linielementform (ds^2=W^2d\theta^2) enthält eine kovariante skalare Wirkung den inversen metrischen Faktor im kinetischen Term:
\[
S=\int d\theta\left[\frac{1}{2W}\,\dot{\boldsymbol\Phi}^{\mathsf T}\mathsf K\dot{\boldsymbol\Phi}-W V(\boldsymbol\Phi)\right],
\qquad
\frac{d}{d\theta}(W^{-1}\mathsf K\dot{\boldsymbol\Phi})+W\nabla V=0.
\]
Für konstantes \(\mathsf K\) und (V=\tfrac12\boldsymbol\Phi^{\mathsf T}\mathsf M^2\boldsymbol\Phi) folgt
\[
\mathsf K\ddot{\boldsymbol\Phi}-\frac{\dot W}{W}\mathsf K\dot{\boldsymbol\Phi}+W^2\mathsf M^2\boldsymbol\Phi=0.
\]
Das ist eine **bedingte [B] Variationsrechnung** für ein eindimensionales skalares Modell, keine aus dem Korpus hergeleitete FFGFT-Wirkung. In einer vollständigen vierdimensionalen konformen Metrik unterscheiden sich die Potenzen des konformen Faktors wiederum; dafür muss die vollständige Torusmetrik und der Feldinhalt angegeben sein.

Zudem ist (\boldsymbol\Phi(\theta)=a(\theta)\boldsymbol\phi) eine Annahme über Feldamplituden. Sie folgt nicht daraus, dass die Eigenmassen des Operators gemeinsam laufen. Die geforderte Massenhülle müsste vielmehr als (\mathsf M^2(\theta)=a^2(\theta)\mathsf M_0^2) aus einer dynamischen Modulusgleichung folgen. A075 gibt einen Modenoperator mit Eigenmassen an; eine Bewegungsgleichung für diesen gemeinsamen Modulus liefert der eingefügte Ansatz nicht. Seine „Minimalwirkung“ ist daher **[SETZUNG]**, keine eindeutige Wirkungsauswahl. Der Schluss, diese Wirkung beweise oder widerlege die gemeinsame Massenhülle, trägt so nicht.

Im eingefügten DESI-Schritt fehlt außerdem ein Faktor. Mit (1+z=e^{\theta/(2\pi)}) gilt (dz/d\theta=(1+z)/(2\pi)). Unter der zusätzlichen Wegannahme (d\chi/d\theta=W) lautet das AP-Verhältnis
\[
\frac{D_M}{D_H}=\chi\frac{dz/d\theta}{d\chi/d\theta}
=\frac{\chi(1+z)}{2\pi W}.
\]
Für (f=0) ist (W=1), (\chi=\theta=2\pi\ln(1+z)), also
\[
\frac{D_M}{D_H}=(1+z)\ln(1+z),
\]
nicht (\ln(1+z)). Das stimmt mit Dok. 392 überein. Das dortige Prüfskript ergibt gegen die sechs DESI-DR2-Werte (\chi^2=37{,}3); bei (z=2{,}330) sagt die Kurve (4{,}006) statt (4{,}518\pm0{,}097) voraus ((-5{,}3\sigma)). Die Behauptung des eingefügten Textes, diese Kurve sei noch schlechter und liege bei (z\simeq1) bei etwa 0,9–1,0, ist daher falsch. **[X]** bleibt die Exponentialkurve trotzdem nach dem DESI-Test aus Dok. 392.

Die Wahl (f=0) ist hier nur der glatte Grenzfall. Ein nichtverschwindendes (f) ändert sowohl den integrierten Weg (\chi) als auch dessen lokale Ableitung. Solange (f) nicht unabhängig aus der Geometrie folgt, wäre ein auf DESI abgestimmtes Profil eine Anpassung und keine Schließung der FFGFT-Projektionslücke **[S]**.

## Lambda-unabhängige Gegenprobe mit kosmischen Chronometern

Als zusätzliche Observable verwende ich (H(z)), das aus der differentiellen Alterung passiv entwickelter Galaxien geschätzt wird. Die Methode setzt keine (Lambda)-CDM-Distanzkurve voraus, benötigt aber Sternpopulationsmodelle zur Altersbestimmung. Moresco et al. quantifizieren dafür korrelierte systematische Fehler; die öffentliche 32-Punkte-Datei weist selbst darauf hin, dass sie keine vollständige Kovarianzmatrix enthält. Darum wird hier nur die Kompilation als explorative Probe ausgewertet und die 17 dort als unkorreliert markierten Zeilen werden separat verwendet.

Für die zuvor geprüfte Exponential-Massenlesart gilt bedingt (H(z)=H_0(1+z)) (Dok. 392). Das gewichtete lineare Profil über die 17 Chronometerpunkte gibt
\[
H_0^{\rm CC}=65{,}06\pm2{,}67\ \mathrm{km\,s^{-1}\,Mpc^{-1}},\qquad
\chi^2=7{,}73\quad(16\ \mathrm{Freiheitsgrade}).
\]
Mit dem FFGFT-Wert (H_0=66{,}82\ \mathrm{km\,s^{-1}\,Mpc^{-1}}) als **extern kalibrierter** Eingabe (P20/R175, nicht als unabhängige Vorhersage) erhält man auf denselben 17 Punkten \(\chi^2=8{,}16\). Die Exponentialform wird von dieser Chronometer-Stichprobe also nicht verworfen **[K]**. Das ist keine Bestätigung: Die Fehler sind breit, die Kovarianz-/Populationssystematik ist nicht vollständig modelliert, und (H(z)) testet eine andere Observable als DESIs AP-Verhältnis.

Die Chronometerdaten belegen daher weder, dass die DESI-AP-Messung falsch ist, noch dass die Massenlesart vollständig hergeleitet wäre. Sie zeigen eine prüfbare Spannung in der Reichweite der Messungen: Die einfache Exponential-Massenlesart ist mit der hier betrachteten (H(z))-Stichprobe verträglich, scheitert aber weiterhin am DESI-AP-Punkt bei (z=2{,}33) nach Dok. 392. Eine entscheidende Gegenüberstellung verlangt eine gemeinsame Beobachtungsmodellierung beider Observablen einschließlich Chronometerkovarianz und derselben FFGFT-Projektionsregel.

Reproduktion: `massenlauf_chronometer_probe.py`. Datenquelle: öffentliche Tabelle `Hz_data_32points.csv` aus der verlinkten CC-Kompilation; Methodik und Systematik: Moresco et al. (2020), arXiv:2003.07362. Der Lauf benutzt keine \Lambda-Kurve und keine integrierte Distanzleiter.

### Ergänzung: veröffentlichte Moresco-Kovarianz

Als Robustheitskontrolle wurde zusätzlich die 15-zeilige Tabelle `HzTable_MM_BC03.dat` aus dem Autorenrepository gerechnet. Das Autoren-Notebook bildet
\[
C_{ij}=\delta_{ij}\,\sigma_{H_i}^{2}
H_iH_j\bigl(s_{i,\mathrm{IMF}}s_{j,\mathrm{IMF}}+s_{i,\mathrm{SPSooo}}s_{j,\mathrm{SPSooo}}\bigr)
\]
mit den relativen Systematikanteilen \(s\) als Dezimalzahlen. Das entspricht dort dem ausdrücklich gezeigten Vorschlag \(C=C_{\rm diag}+C_{\rm IMF}+C_{\rm SPSooo}\). Die Modellbeiträge werden vollständig korreliert behandelt; die tabellierten Gesamtfehler bleiben auf der Diagonale. Daten- und Systematiktabellen sowie die Rechenvorschrift sind im [Autorenrepository zur CC-Kovarianz](https://gitlab.com/mmoresco/CCcovariance/-/tree/master) einsehbar; die 15 Messzeilen stehen in [`HzTable_MM_BC03.dat`](https://gitlab.com/mmoresco/CCcovariance/-/blob/master/data/HzTable_MM_BC03.dat), die Systematikwerte in [`data_MM20.dat`](https://gitlab.com/mmoresco/CCcovariance/-/blob/master/data/data_MM20.dat).

Für das Modell \(H(z)=H_0(1+z)\) ergeben sich mit dieser Kovarianz:

| Kovarianzvariante | profiliertes \(H_0\) [km s\(^{-1}\) Mpc\(^{-1}\)] | \(\chi^2_{\rm fit}\) / dof | \(\chi^2(H_0=66{,}82)\) / dof |
|---|---:|---:|---:|
| Autoren-Vorschlag: diagonal + IMF + SPSooo | \(61{,}452\pm3{,}547\) | 7,746 / 14 | 10,036 / 15 |
| Sensitivität: zusätzlich Sternbibliothek | \(59{,}521\pm6{,}125\) | 7,596 / 14 | 9,016 / 15 |
| Sensitivität: volle SPS- und Sternbibliothek statt SPSooo | \(57{,}680\pm6{,}628\) | 7,426 / 14 | 9,327 / 15 |

Die beiden letzten Zeilen sind hier definierte Sensitivitätsvarianten, keine vom Autor als bevorzugt ausgewiesenen Fits. Für den Punkt bei \(z=1{,}965\) reicht das Systematikgitter nur bis \(z=1{,}475\). Das Original-Notebook benutzt `numpy.interp`, das außerhalb des Gitters den letzten Tabellenwert übernimmt; das Skript reproduziert dieses Verhalten. Der hohe-\(z\)-Systematikanteil dieses Punktes ist damit **fortgeschrieben**, nicht eigens gemessen. Entsprechend ist diese Rechnung keine neue unabhängige Kalibration und der Fehlerbalken für \(H_0\) hängt sichtbar von der gewählten Systematikvariante ab.

Auch unter der veröffentlichten Kovarianz wird die Exponentialform durch diese Chronometerpunkte nicht verworfen: die angepassten \(\chi^2\)-Werte sind klein. Das bedeutet nur, dass die Chronometerdaten mit der Form vereinbar sind; der angepasste Wert für \(H_0\) liegt unter der extern eingesetzten FFGFT-Kalibration, und die Stichprobe ist sensitiv auf die Behandlung systematischer Fehler. Die Rechnung hebt den DESI-AP-Ausschluss in Dok. 392 nicht auf. Ein gemeinsamer Schluss erfordert eine aus der FFGFT unabhängig hergeleitete Projektionsregel und eine konsistente gemeinsame Likelihood für beide Observablen.

## Fourierprobe der statischen Torusquelle

Die offene Möglichkeit einer aus der Quelle bestimmten Massenverteilung lässt sich direkt testen. Ich löse die statische Gleichung aus Dok. 403/A142 auf einem periodischen \(T^3\), zunächst für eine einzelne glatte Fourierstörung. Schreibe \(g=4\pi G\), wähle eine Wellenzahl \(\mathbf k\), setze \(g\rho_0=|\mathbf k|^2\), und wähle als **[SETZUNG]** eine positive Dichte
\[
\rho(\mathbf x)=\rho_0\,[1-\delta\sin(\mathbf k\cdot\mathbf x)],\qquad |\delta|<1.
\]
Für \(\Delta\mu=(g\rho+\Lambda_T)\mu\) ergibt die Störungstheorie bis zur zweiten Ordnung
\[
\Lambda_T=-|\mathbf k|^2+\frac{\delta^2|\mathbf k|^2}{2}+O(\delta^4),\qquad
\frac{\mu}{\mu_0}=1+\delta\sin(\mathbf k\cdot\mathbf x)
-\frac{\delta^2}{8}\cos(2\mathbf k\cdot\mathbf x)+O(\delta^3).
\]
Einsetzen zeigt, dass die Gleichung in den Ordnungen \(\delta^0,\delta^1,\delta^2\) erfüllt ist **[B]**. Die Dichte bleibt positiv. Die Amplitude und Richtung der Quelle sind jedoch gewählt, nicht aus der FFGFT-Modenauswahl gewonnen.

Eine unabhängige Fouriermatrix-Diagonalisierung mit Moden \(n=-16,\ldots,16\), \(\delta=0{,}01\), ergibt \(\Lambda_T=-0{,}999950002187\) statt des Zweitordnungswerts \(-0{,}999950000000\) in Einheiten \(|\mathbf k|^2=1\). Die Differenz \(2{,}2\times10^{-9}\) ist ein numerischer Konsistenzcheck dieser gewählten Störungsquelle, keine FFGFT-Vorhersage.

Nun folgt eine bedingte Beobachterprojektion. Setze \(\mathcal T=1/\mu\), und verwende für den schwachen Grenzfall \(N=(\mathcal T/\mathcal T_o)^{1/2}\), \(B=(\mathcal T/\mathcal T_o)^{-1/2}\). Das ist nur die erstordentliche PPN-Motivation; Dok. 403 weist darauf hin, dass diese Potenzwahl den zweiten PPN-Koeffizienten nicht schließt. In einer statischen Metrik \(ds^2=N^2dt^2-B^2d\mathbf x^2\) gilt für einen Lichtstrahl \(d\chi=(B/N)dl\), und für die gravitative Endpunkt-Rotverschiebung \(1+z=N_o/N_e\). Entlang einer Sichtlinie \(\mathbf x=s\mathbf n\) folgt daher bedingt
\[
\ln(1+z)=\frac{\delta}{2}\sin[(\mathbf k\cdot\mathbf n)s]+O(\delta^2),
\quad
\chi(s)=s+\delta\,\frac{1-\cos[(\mathbf k\cdot\mathbf n)s]}{\mathbf k\cdot\mathbf n}
O(\delta^2).
\]
Für kleine \(s\) ist \(z\simeq\frac{\delta}{2}(\mathbf k\cdot\mathbf n)s\). Beim Blick in Gegenrichtung ändert der lineare Term sein Vorzeichen. Der kontrollierte Beispielmodus liefert somit **keinen isotropen, überall positiven Hubble-Anstieg**; nach einer vollen Periode kehrt auch der Endpunkt-Takt zum Ausgangswert zurück. Die Wegkorrektur ändert den Lichtlaufweg, beseitigt diese Eigenschaft der Endpunkt-Rotverschiebung aber nicht.

Das ist kein Ausschluss aller statischen FFGFT-Modelle: Es schließt nur die Interpretation eines glatten statischen **skalaren Endpunktfelds** als isotropes kosmologisches Rotverschiebungsgesetz aus. Allgemeiner hat jedes glatte skalare Taktfeld am Beobachter einen linearen Gradiententerm \(\nabla N\cdot\mathbf n\), der unter \(\mathbf n\mapsto-\mathbf n\) das Vorzeichen wechselt. Ist der Gradient null, beginnt die Änderung mindestens quadratisch in der Entfernung. Zudem ist in einer stationären Geometrie die Lichtfrequenz entlang der Ausbreitung durch die zeitartige Killing-Symmetrie erhalten; ein bloßer statischer optischer Wegzuschlag erzeugt keine kumulative Frequenzverschiebung **[E]**.

Damit bleiben konkrete Alternativen, aber sie brauchen zusätzliche Mechanismen: (i) eine zeitabhängige Torusmetrik oder Modendynamik, (ii) einen wirklich pfadabhängigen Frequenz-/Energieübertrag statt einer reinen statischen Wegverlängerung oder (iii) eine andere, beobachterabhängige Projektion samt expliziter Winkelvorhersage. Dok. 295 liefert eine diskrete Defektrekursion, doch die Identifikation ihrer Stufe und Phase mit kosmologischer Entfernung bleibt **[S]**. Dok. 313/404 liefert eine Halbzyklus-Konsistenzrechnung für \(\kappa\), verwendet in der Übersetzung aber eine Friedmann-Beziehung und setzt den Halbzyklus voraus; es ist daher noch keine unabhängige Vorwärtsregel.

Reproduktion: `massenlauf_torus_quellen_probe.py`. Mit \(\delta=0{,}01\), \(|\mathbf k|=1\) und einer Sichtlinie parallel zu \(\mathbf k\) ergibt das Skript bei \(s=0{,}1\) bedingt \(z=+4{,}992\times10^{-4}\), in Gegenrichtung \(z=-4{,}992\times10^{-4}\); bei \(s=\pi\) ist \(z=0\). Diese Zahlen illustrieren die gewählte Quelle und Clockprojektion; sie sind keine FFGFT-Vorhersage oder DESI-Anpassung.

## Dynamischer Modenlauf: adiabatische KK-Probe

Der nächste Kandidat ist eine gemeinsame zeitabhängige Torusperiode \(P(t)\). Für einen Kreis mit ganzzahliger Mode \(n\) gilt spektral \(\omega_n(t)=2\pi n/P(t)\); bei der zusätzlichen KK-Identifikation \(m_nc^2=\hbar\omega_n\) folgt \(m_n(t)/m_{n,0}=P_0/P(t)\). Adiabatisch muss \(|\dot\omega_n|/\omega_n^2=|\dot P|/(2\pi n)\ll1\) gelten. Die FFGFT legt diese veränderliche Periode oder ihre Bewegungsgleichung nicht fest; die nachfolgende Identifikation mit Dok. 295 ist daher **[S]**.

Die natürlichste einfache Zuordnung setzt die effektive KK-Periode proportional zum Spiralradius aus Dok. 295, \(P/P_0=\rho/75\), und identifiziert den Spiralwinkel mit dem normierten radialen Weg, \(\beta=\chi/R_H\). Dann erzwingt die dortige Log-Spirale
\[
1+z=\frac{P_{\rm em}}{P_0}=\frac{\rho}{75}=e^{\beta/(2\pi)}.
\]
Für \(D_M=R_H\beta\), \(D_H=c/H\) und \(H/H_0=dz/d\beta\) ergibt sich
\[
\frac{D_M}{D_H}=\beta\frac{dz}{d\beta}=(1+z)\ln(1+z).
\]
Die isotrope gemeinsame Periode kann also formal einen monotonen Rotverschiebungsverlauf erzeugen; die adiabatische Modenkinematik wählt seine Form aber nicht unabhängig aus. Genau diese einfache Log-Spiral-Projektion ist bereits am DESI-AP-Test **[X]**: Das glatte Gesetz liefert \(\chi^2=37{,}268/6\), vor allem wegen \(z=2{,}33\), wo \(D_M/D_H=4{,}006\) statt \(4{,}518\pm0{,}097\) folgt (\(-5{,}28\sigma\)). Setzt man statt der glatten Spirale die exakte \(\xi_n\)-Rekursion aus Dok. 295 ein, erhält man \(\chi^2=37{,}575/6\) und am selben Punkt \(4{,}010\) (\(-5{,}24\sigma\)). Die endliche Rekursionskorrektur behebt den Hochrotverschiebungsfehler nicht.

Damit ist der dynamische Schritt konkret eingegrenzt: Eine isotrope Modenperiode ist eine mögliche Modellklasse, doch die direkt aus Dok. 295 übernommene Laufkurve scheitert am Beobachtungstest. Eine andere \(P(t)\)-Kurve könnte den AP-Verlauf treffen, wäre ohne eine FFGFT-Euler-Lagrange-Gleichung für die Torusmoduli aber eine angepasste Funktion. Für echte Vorhersage fehlt weiterhin eine Wirkung oder Spektraldynamik, die \(P(t)\) auswählt, sowie eine daraus abgeleitete Beobachter- und Lichtwegabbildung.

Reproduktion: `massenlauf_adiabatischer_modenlauf.py`; die zugrunde liegenden Rekursionsdaten werden zusätzlich von `massenlauf_projektionspruefung.py` berechnet.

## Dynamische Prüfung des stabilisierten Torusradius aus Dok. 312

Dok. 312, Beiblatt C1, gibt ein effektives Potential für eine Zyklenlänge (L) vor. Für die Bewegung ergänze ich ausdrücklich den kanonischen kinetischen Term mit einer zunächst freien Modenträgheit (M_{m mod}>0):
\[
S[L]=\int dt\left[\frac12 M_{\rm mod}\dot L^2-V(L)\right],\qquad
V(L)=N_wT_wL+\frac{2\pi N_k\hbar c}{L}.
\]
Die Euler-Lagrange-Gleichung und Krümmung des Potentials lauten
\[
M_{\rm mod}\ddot L+N_wT_w-\frac{2\pi N_k\hbar c}{L^2}=0,
\qquad V''(L)=\frac{4\pi N_k\hbar c}{L^3}>0.
\]
Damit ist das Minimum linear stabil. Für (L=L_*+\ell), (|\ell|\ll L_*), folgt
\[
\ddot\ell+\omega_{\rm mod}^2\ell=0,\qquad
\omega_{\rm mod}^2=\frac{4\pi N_k\hbar c}{M_{\rm mod}L_*^3}.
\]
Diese Herleitung ist **[B|bedingt auf das kinetische Modell]**; Dok. 312 selbst kennzeichnet die Radiusstabilisierung als Spielzeugmodell **[S]** und lässt (M_{\rm mod}) offen.

### Normierte Form und eine explizite, aber zusätzliche Trägheitswahl

Mit (q=L/L_*), (\tau=H_0t), und der Gleichgewichtsbedingung (N_wT_w=2\pi N_k\hbar c/L_*^2) ergibt sich
\[
q''+\lambda(1-q^{-2})=0,\qquad
\lambda=\frac{N_wT_w}{M_{\rm mod}L_*H_0^2},
\]
wobei Striche Ableitungen nach (\tau) bezeichnen. Die kleine-Schwingungsfrequenz ist (\omega_{\rm mod}^2/H_0^2=2\lambda). Das Potential allein bestimmt also nur die Gleichgewichtslänge und das Vorzeichen der Stabilität, nicht die Zeitskala.

Als reine Größenordnungsprobe setze ich zusätzlich (L_*=2\pi c/H_0), (N_w=N_k=1), (T_w=\hbar H_0^2/(2\pi c)) wie in Dok. 312 und wähle
\[
M_{\rm mod}=V(L_*)/c^2=2\hbar H_0/c^2.
\]
Diese letzte Identifikation „Modenträgheit = Energie am Minimum geteilt durch (c^2)“ steht nicht im Korpus und ist **[SETZUNG]**. Nur unter dieser Zusatzwahl folgt
\[
\lambda=\frac{1}{8\pi^2},\qquad
\omega_{\rm mod}=\frac{H_0}{2\pi}.
\]
Mit (H_0=66{,}82\,\mathrm{km\,s^{-1}\,Mpc^{-1}}) ergibt dies bedingt (\omega_{\rm mod}=3{,}4465\times10^{-19}\,\mathrm{s^{-1}}) und eine volle Kleinschwingungsperiode (2\pi/\omega_{\rm mod}=577{,}7\) Milliarden Jahre. Diese Zahl ist keine FFGFT-Vorhersage, sondern zeigt quantitativ, wie stark die Antwort von der offenen Trägheit abhängt.

### Konsequenz für den kosmischen Massenlauf

Falls man zusätzlich (m/m_0=L_*/L=1/q) identifiziert, ist die Gleichgewichtslösung (q=1) ein **konstanter** Massenlauf. Kleine freie Störungen schwingen um diesen Wert; sie liefern ohne Anregung, Dissipation oder zeitabhängige Quelle keinen monotonen Verlauf wie (m/m_0=1/(1+z)). Eine solche Quelle oder Reibung ist in C1 nicht angegeben. Zudem ist (L) dort die Zyklenlänge des effektiven Stabilisierungspotentials; ihre Gleichsetzung mit der KK-Periode (P(t)) aus der adiabatischen Modenprobe bleibt **[S]**.

**Ergebnis des nächsten Rechenschritts:** Es gibt nun eine bedingte Bewegungsgleichung, lineare Stabilität und eine explizite Formel für die Modenfrequenz. Eine vom Korpus vollständig festgelegte FFGFT-Bewegungsgleichung für den kosmologischen Massenlauf ist damit nicht gewonnen. Die konkrete Lücke ist jetzt eng umrissen: (M_{\rm mod}), die Identifikation (L\leftrightarrow P\), sowie ein Mechanismus für eine Abweichung vom stabilen Minimum müssen aus einer Wirkung oder unabhängigen Torus-/Hilbertraum-Dynamik folgen.

Reproduktion: `massenlauf_modulus_dynamik.py`; das Skript berechnet die Frequenz unter der deklarierten Zusatzwahl und prüft die Dimensions-/Gleichgewichtsrelationen numerisch.

## Finite-Elemente-Probe der rein geometrischen Wegverlängerung

Für eine Wellenlängen-unabhängige Geometrie ist die Strahlenkurve ein Extremum desselben geometrischen Funktionals bei jeder Wellenlänge. Um die Wegverlängerung selbst zu berechnen, verwende ich eine zweidimensionale P1-Finite-Elemente-Diskretisierung der Fermat-Geodäte. Wichtig: Dok. 026 liefert kein gelöstes FFGFT-Feldgleichungssystem. Daher ist das folgende glatte Profil ausdrücklich eine **[SETZUNG]** zur Prüfung der Geometrie, keine aus dem Korpus ausgewählte ξ-Feldlösung:
\[
n(x,y)=1+\xi\sin(\pi x)\sin(2\pi y),\quad 0\le x\le1,\quad
\xi=\frac4{30000},\quad y(0)=y(1)=0.
\]
Für die Fermat-Funktion
\[
\mathcal A[y]=\int_0^1 n(x,y)\sqrt{1+y'^2}\,dx
\]
ergibt die Linearisierung in \(\xi\) die Euler-Lagrange-Gleichung
\[
y''=\partial_y n(x,0)=2\pi\xi\sin(\pi x),\qquad
y(x)=-\frac{2\xi}{\pi}\sin(\pi x)+O(\xi^2).
\]
Die gebrochene P1-Lösung erfüllt die schwache Gleichung; ihre geometrische Bogenlänge ist \(L_{\rm geom}=\sum_j\sqrt{(\Delta x_j)^2+(\Delta y_j)^2}\). Die Gitterverfeinerung liefert:

| P1-Knoten | \(L_{\rm geom}/d-1\) | maximale Auslenkung |
|---:|---:|---:|
| 21 | \(1{,}77413\times10^{-8}\) | \(8{,}48826\times10^{-5}\) |
| 41 | \(1{,}77686\times10^{-8}\) | \(8{,}48826\times10^{-5}\) |
| 81 | \(1{,}77755\times10^{-8}\) | \(8{,}48826\times10^{-5}\) |
| 321 | \(1{,}77776\times10^{-8}\) | \(8{,}48826\times10^{-5}\) |

Der Grenzwert folgt auch analytisch: \(L_{\rm geom}/d-1=\xi^2+O(\xi^4)=1{,}77778\times10^{-8}+O(\xi^4)\). Die Bogenlänge ist größer als die Sehne; das folgt allgemein aus der Dreiecksungleichung. Da \(n\) und die Fermat-Funktion keine Wellenlänge enthalten, ist dieselbe P1-Geodäte für alle Wellenlängen die Lösung (**Achromasie innerhalb dieses Modells**).

**Reichweite:** Diese FEM-Rechnung belegt mathematisch/numerisch die geometrische Wegverlängerung und Frequenzunabhängigkeit für das deklarierte Profil. Sie reproduziert nicht eigenständig eine beobachtete Rotverschiebung: Dazu muss zusätzlich die FFGFT-Zuordnung zwischen Weggröße und Wellenlängen-/Taktverhältnis gelten. Die Formel \(1+z=e^{\xi x}\) aus Dok. 280 ist eine solche Zuordnung; die reine Wegverlängerung als alleiniger kosmischer Mechanismus ist laut Dok. 026/392 und Korrekturregister R174 ausgeschlossen. Der im alten Anhang von Dok. 026 abgedruckte Zufallsfeld-/Dijkstra-Code bezeichnet sich selbst als konzeptionell und löst keine FFGFT-Feldgleichung; die vorliegende Rechnung ist eine transparente, konvergierte FEM-Probe, schließt aber diese Quelllücke nicht.

Reproduktion: `geometrische_wegverlaengerung_probe.py` (nur Python-Standardbibliothek; Knotenverfeinerung 21 bis 321).

### Korpusbasierte Mehrskalenform und Beobachterabhängigkeit

Die vorstehende sinusförmige FEM-Probe ist nur ein Solver-Beispiel; sie darf nicht mit dem FFGFT-Feld verwechselt werden. Die korpusbasierte Rechnung beginnt stattdessen mit der in A040 **[SETZUNG]** vorgegebenen räumlichen Metrik
\[
g_{ij}(\mathbf x)=\delta_{ij}\,[1+\xi f(\mathbf x)],\qquad \xi=4/30000,
\]
wobei (f) beschränkt ist, ihre konkrete räumliche Funktion aber in A040 ausdrücklich offen bleibt. Für eine Quelle (A), einen Beobachter (B), die euklidische Endpunktdistanz (d_{AB}) und die ungestörte Sichtlinie (\mathbf x_{AB}(s)=\mathbf x_A+s\mathbf n_{AB}) expandiert das Längenfunktional zu erster Ordnung:
\[
L_{AB}=\min_\gamma\int_\gamma\sqrt{1+\xi f(\mathbf x)}\,ds
=d_{AB}+\frac{\xi}{2}\int_0^{d_{AB}} f(\mathbf x_{AB}(s))\,ds+O(\xi^2).
\]
Die Gleichheit bis zur ersten Ordnung folgt daraus, dass die gerade Linie bereits die euklidische Länge stationär macht; die erstordentliche Korrektur der Kurve selbst trägt daher erst ab (O(\xi^2)) bei. Mit dem Sichtlinienmittelwert (\bar f_{AB}=d_{AB}^{-1}\int f\,ds) erhält man
\[
\frac{L_{AB}-d_{AB}}{d_{AB}}=\frac{\xi}{2}\bar f_{AB}+O(\xi^2).
\]
Für ein zweites Beobachterpaar (A\to C) steht entsprechend (\bar f_{AC}). Verschiedene Sichtlinien können also verschiedene effektive Wege durch dasselbe Feld ergeben. Das ist die explizite Endpunkt-/Beobachterabhängigkeit; sie benötigt keine vom Feld unabhängige Lichtbahn.

Die Metrik enthält keine Wellenlänge. Bei universeller Kopplung haben daher alle Wellenlängen für dasselbe Endpunktpaar dasselbe Längenfunktional und dieselbe Geodäte: **Achromasie folgt hier bedingt [B] aus der wellenlängenfreien Metrik-Setzung.** Wenn (f\ge0) auf der Sichtlinie, ist der erstordentliche Beitrag nichtnegativ; bei (\bar f_{AB}>0) wird der Weg länger. A040 fordert jedoch nur „beschränkt“, nicht (f\ge0), und gibt (\bar f_{AB}) nicht vor. Das Vorzeichen und der Zahlenwert für konkrete Beobachter sind deshalb keine aus A040 allein bestimmte Vorhersage **[S]**.

Für die Skalenrekursion A050 ist (\xi_{n+1}=\xi_n(1-100\xi_n)) **[SETZUNG]**, und Dok. 295 leitet daraus die logarithmische Zeit-Windung ab **[B]**. A283 beschreibt die Verfeinerung nach innen mit steigender Masse und kürzeren Compton-Längen **[B]**. Um dies in ein räumliches FEM-Gitter einzubauen, müsste man ein skalenaufgelöstes (f_n(\mathbf x)), die Zuordnung der Stufe (n) zur räumlichen Auflösung (\ell_n), und die Zusammensetzungsregel der Metrik über Stufen angeben. Die Annahme (g^{(N)}_{ij}=\delta_{ij}[1+\sum_{n=0}^N\xi_n f_n]) wäre beispielsweise ein möglicher Ansatz, ist aber keine in A040/A050/A283 festgelegte Regel. A075 bestätigt, dass die vollständigen Geometriefunktionen (f(\vartheta)) und (k^{\mu\nu}(\vartheta)) noch nicht geschlossen sind; Dok. 026s Listing nennt seinen Zufallsfeld-/Dijkstra-Code selbst konzeptionell.

**Was die Rechnung somit bereits ergibt:** Die korpusseitige Metrikform liefert eine explizite Formel für beobachterabhängige Weglängen und für bedingte Achromasie. Die vorhandene Skalenrekursion und die Beschreibung der inneren Verfeinerung müssen dabei berücksichtigt werden; sie legen für sich aber noch nicht (f_n(\mathbf x)), (\ell_n) oder die Metrikzusammensetzung fest. Deshalb lässt sich aus ihnen ohne Zusatzregel noch keine eindeutige Zahl für die Mehrskalen-Wegverlängerung ausrechnen. Die zuvor genannte FEM-Zahl (1{,}7778\times10^{-8}) gilt ausschließlich für das dort deklarierte sinusförmige Beispielprofil und ist **keine FFGFT-Zahl**.

### Beobachtergerade und wellenlängenabhängige Ablenkung

Für die hier behandelte Frage ist zwischen innerem Feldweg und beobachteter Bahn zu unterscheiden: Die innere fraktale Verformung wird in der Beobachterbeschreibung auf die gerade Verbindung zwischen Quelle und Beobachter projiziert. Ist diese Projektion für alle Wellenlängen dieselbe geometrische Gerade, gibt es **keine wellenlängenabhängige Ablenkung**. Das ist die geometrische Aussage der Achromasie-Korrektur in Dok. 190/K6 und Dok. 280. Sie betrifft die Ablenkungsrichtung; eine numerische Bestätigung durch die bisherige FEM-Probe liegt nicht vor, weil diese die Beobachterprojektion nicht implementiert. Eine solche FEM-Erweiterung wäre für eine numerische Demonstration erforderlich, aber nicht für den geometrischen Schluss unter der genannten Projektionsannahme. Die genaue quantitative Mehrskalen-Weglänge bleibt davon getrennt.

## Offene Fragen neu geordnet: Rotverschiebung als Distanzwirkung

Ausgangspunkt ist die FFGFT-Aussage „Rotverschiebung entsteht durch zurückgelegte Distanz im statischen Feld“. Dabei ist eine Korpuspräzisierung nötig: **Distanz als Ursache** kann die kumulative geometrische Wirkung einschließlich der mitlaufenden Massen-, Uhren- und Maßstäbe-Lesart meinen. Der engere Mechanismus „Energieverlust nur am Photon“ ist laut Dok. 392/R174 nicht ausreichend; die vollständige kosmische Lesart ist dort M. Diese Unterscheidung ändert nicht den statischen Rahmen, sondern sagt, welche Observable aus dem Distanzmechanismus mitberechnet werden muss.

| Schritt | Was der Korpus vorgibt | Prüfung/Status | Was noch zu bestimmen ist |
|---|---|---|---|
| 1. Kausalannahme | Statisches Feld; kumulative Weg-/Geometriewirkung; Achromasie laut Dok. 280 und 190/K6 | **[B]** innerhalb des angesetzten wellenlängenfreien Geometriemechanismus; kein wellenlängenabhängiger Ablenkungswinkel, wenn dieselbe Beobachterprojektion gilt | Für die reine Ablenkungsfrage ist keine neue Physikgleichung nötig; eine numerische FEM-Demonstration der Projektion wäre ergänzend |
| 2. Definition der Distanz | Dok. 026/280 verwenden (d), (L_{\rm eff}), (x); Dok. 295 liefert eine dimensionslose Spiralenphase; die Beobachterbeschreibung projiziert auf eine gerade Verbindung | Vorhanden, aber Symbole bezeichnen noch nicht durchgehend dieselbe messbare Distanz | Festlegen, ob (d) Koordinatenabstand, beobachterprojizierte Strecke oder Referenzstrecke ist; (x) braucht eine dimensionslose Definition |
| 3. Feld über Skalen | A040: (g=\eta(1+\xi f)), (D_f=3-\xi); A050: Rekursion; A283: innere Verfeinerung und kürzere Compton-Skalen | Bausteine vorhanden; A040 führt (f) als beschränkte Funktion, deren konkrete Form unbestimmt ist; A075 lässt die vollständigen Geometriefunktionen offen | Räumliches (f_n(\mathbf x)), Zuordnung der Stufe zur Auflösung und Kompositionsregel über Skalen aus dem Torus-/Feldmodell gewinnen |
| 4. Effektive Weglänge | Dok. 026/280 verwenden (z=(L_{\rm eff}-d)/d); geometrisch also (1+z=L_{\rm eff}/d) | **[B]** algebraische Umformung dieser Definition | (L_{\rm eff}(d;A,B)) für Quelle und Beobachter aus dem Mehrskalenfeld berechnen |
| 5. Rotverschiebungsgesetz | Dok. 280 setzt zusätzlich (1+z=e^{\xi x}) an; für kleine (z) lineare Näherung | Die reine Exponentialform, als Koordinatenabstand in der Massenlesart gelesen, ist durch AP/DESI **[X]** (Dok. 392/R153). Sie kann daher nicht das globale Gesetz sein | Die Geometrie muss eine andere, nicht-exponentielle Funktion (z(d)) beziehungsweise (L_{\rm eff}(d)) liefern; bei (1+z=L_{\rm eff}/d) wäre die notwendige Kompatibilität (L_{\rm eff}/d=1+z(d)) direkt zu prüfen |
| 6. Mitlaufende Maßstäbe | Dok. 392: volle Massenlesart besteht Lichtkurven-, Temperatur- und Tolman-Prüfung; AP prüft das Entfernungsgesetz | **[B]/[K]** für dieselbe Funktion (a=m/m_0) in der konform flachen Darstellung | Den Massen-/Taktfaktor als Funktion derselben Distanz aus dem Feld ableiten, statt ihn aus einer vorgegebenen kosmologischen Zielkurve einzusetzen |
| 7. Beobachtungstest | DESI liefert AP-Abstandsverhältnisse; das Exponentialgesetz wurde getestet und scheitert bei hohem (z) | **[X]** für den einfachen Kandidaten; die Log-Spiral-Probe ist ebenfalls **[X]** unter ihren ausgewiesenen Zuordnungen | Das aus Schritten 1–6 ohne DESI-Eingabe hergeleitete Gesetz gegen dieselben BAO-Daten testen; die Halbzyklus-(\kappa)-Rechnung aus Dok. 404 ist wegen ihrer Friedmann-Übersetzung noch kein unabhängiges (z(d)) |
| 8. Absolute Skala | (H_0)-Strukturform mit Exponent 10, aber kalibrierter Skala; P20 | **[K]** mit Kalibrierung, Vorwärtsableitung offen | Erst nach dem dimensionslosen Gesetz (z(d/R_H)) die absolute Distanzskala unabhängig festlegen |

### Systematische Reihenfolge der nächsten Rechnungen

1. **Definitionsabgleich:** (d), (x), (L_{\rm eff}), (z) und beobachterbezogene Endpunkte in einer gemeinsamen Notation festschreiben. Aus der Wegdefinition folgt (1+z=L_{\rm eff}/d); die Exponentialgleichung wird nur als bereits getesteter Kandidat geführt.
2. **Korpusfeld einsetzen:** (D_f), ξ-Rekursion, (K_{\rm frak}) und (m(\theta))/Compton-Längenskalen auflösen, ohne eine DESI-κ-Kurve einzuspeisen. Die räumliche Quellen-/Profilregel und die Stufenzuordnung müssen aus vorhandenen Torus-/Feldgleichungen kommen oder als explizite [SETZUNG] markiert werden.
3. **Beobachterwege berechnen:** Für jedes Endpunktpaar den inneren Mehrskalenweg und seine gerade Beobachterprojektion berechnen. Dieselbe Geometrie muss für alle Wellenlängen verwendet werden; damit ist die Ablenkungsprüfung vom Rotverschiebungs-/Energiegesetz getrennt.
4. **Vorwärtsabbildung bilden:** Aus der kumulierten Distanzwirkung (L_{\rm eff}(d)) und der FFGFT-Massen-/Taktlesung (\tilde Tm=1) das vollständige (z(d)) ableiten. Es muss den lokalen linearen Grenzfall und den im Korpus behaupteten Extremwert-/Umkehrbereich zugleich erfüllen.
5. **Falsifikation:** Erst danach die daraus berechneten BAO/AP-Größen mit DESI vergleichen. Kein Parameter darf aus demselben Testdatensatz als unabhängige Vorhersage ausgegeben werden.

**Ergebnis der systematischen Prüfung:** Die kausale Leitidee „Rotverschiebung durch Distanz im statischen Feld“ und die achromatische Beobachterprojektion sind im Korpus verankert. Offen ist nicht mehr diese Grundidee, sondern die durchgängige quantitative Kette **rekursives Feld → beobachterbezogene Mehrskalen-Weglänge → vollständiger Massen-/Taktfaktor → nicht-exponentielles (z(d)) → DESI-Abstände**. Der Korpus enthält bereits Teile dieser Kette und schließt die einfache Exponentialvariante aus; die fehlende Vorwärtsabbildung darf daher nicht durch einen aus DESI zurückgerechneten Verlauf ersetzt werden.

### Rechenschritt 1 abgeschlossen: Distanzdefinition und lokale Normierung

Aus der Korpusdefinition
\[
z(d)=\frac{L_{\rm eff}(d)-d}{d}
\]
folgt exakt
\[
1+z(d)=\frac{L_{\rm eff}(d)}{d},\qquad
\Delta L(d):=L_{\rm eff}-d=d\,z(d).
\]
Diese Identität ist **[B]** aus der Definition. Im lokalen Grenzfall fordert Dok. 280 (z\simeq H_0d/c=d/R_H) (mit (H_0) als kalibrierter Skala, R137/P39). Damit muss der kumulierte Wegüberschuss zunächst quadratisch wachsen:
\[
z(d)\simeq\frac d{R_H}\quad\Longrightarrow\quad
\Delta L(d)\simeq\frac{d^2}{R_H},\qquad
\frac{L_{\rm eff}}d\simeq1+\frac d{R_H}.
\]
Die Dimensionen stimmen: (z) ist dimensionslos, (R_H^{-1}) hat Einheit (\mathrm{Mpc}^{-1}), und (\Delta L) hat Länge. Mit (H_0=66{,}82\,\mathrm{km\,s^{-1}\,Mpc^{-1}}) und (c=299792{,}458\,\mathrm{km\,s^{-1}}) ergibt sich
\[
R_H=\frac c{H_0}=4486{,}568\,\mathrm{Mpc},\qquad
R_H^{-1}=2{,}228875\times10^{-4}\,\mathrm{Mpc}^{-1}.
\]

| (d) | lokales (z\simeq d/R_H) | erforderlicher (\Delta L\simeq d^2/R_H) |
|---:|---:|---:|
| 1 Mpc | (2{,}2289\times10^{-4}) | (2{,}2289\times10^{-4}\) Mpc |
| 10 Mpc | (2{,}2289\times10^{-3}) | (2{,}2289\times10^{-2}\) Mpc |
| 100 Mpc | (2{,}2289\times10^{-2}) | (2{,}2289\) Mpc |
| 500 Mpc | (1{,}1144\times10^{-1}) | (55{,}7219\) Mpc |

Das legt eine konkrete Anforderung an die Feldrechnung fest: Ein ortsunabhängiger konstanter Wegfaktor (L_{\rm eff}/d=\text{const.}) könnte kein wachsendes (z(d)) erzeugen. Das lokale Gesetz verlangt, dass der **kumulierte relative Überschuss** selbst mit der Beobachterdistanz anwächst. Wie die rekursive Feldstruktur diesen Verlauf erzeugt, ist der nächste Rechenschritt.

Die Skalennormierung der Exponentialform lässt sich damit ebenfalls eindeutig prüfen. Aus (1+z=e^{\xi x}) und (z\simeq d/R_H) folgt lokal (x\simeq d/(\xi R_H)). Wird diese Normierung fortgesetzt, erhält man (1+z=e^{d/R_H}), genau die globale Exponentialvariante, die Dok. 392/R153 am AP-Test **[X]** verwirft. R137 bestätigt, dass die Wegskala in der alten Schreibweise nicht unabhängig ausgewiesen ist, sondern über (H_0) kalibriert wurde. Damit ist die Exponentialform keine noch offene Lösung; die noch herzuleitende Feldabbildung muss im Nahbereich (\Delta L\sim d^2/R_H) reproduzieren und bei großen Distanzen von der Exponentialform abweichen.

Reproduktion der Normierung und Zahlentabelle: `massenlauf_distanzdefinition.py`. Das Skript berechnet nur die lokale, kalibrierte Grenzanforderung und vergleicht sie mit der verworfenen Exponentialfortsetzung; es enthält keine angenommene FFGFT-Mehrskalenlösung.

### Rechenschritt 2: Was die Rekursion für (z(d)) festlegt

Die A050-Rekursion wird in Dok. 295 asymptotisch in die kumulierte Defektphase und den Spiralradius übersetzt:
\[
\xi_{n+1}=\xi_n(1-100\xi_n),\quad
D(n)=\sum_{j<n}100\xi_j\simeq\ln(1+n/75),\quad
\rho(n)=75+n,\quad \beta=2\pi D.
\]
Damit gilt asymptotisch (\rho/75=e^{\beta/(2\pi)}). Die Rekursionsbeziehung ist eine interne Skalen-/Phasenbeziehung; ihr Status ist nach R167 zu präzisieren: Die Zahl 100 ist eine motivierte **[SETZUNG]** mit drei Stützen, keine Vorwärtsherleitung. Die daraus unter dieser Setzung folgende Spiralrelation ist keine beobachtete Distanzzuordnung: A050 sagt ausdrücklich, dass aus der Rekursion allein kein physikalischer Ableseschritt (n(d)) ausgezeichnet wird.

Die naheliegende Zuordnung (1+z=\rho/75=1+n/75), (\theta=\beta) ergibt (1+z=e^{\theta/(2\pi)}). Mit der AP-Definition dieser Projektionsprobe sagt sie für DESI am höchsten Messpunkt (D_M/D_H=4{,}0102) voraus, statt (4{,}518\pm0{,}097); über sechs Punkte (\chi^2=37{,}575). Die glatte Spiralgrenze ergibt (\chi^2=37{,}268). Beide sind **[X] für genau diese Abbildungen**, nicht für die Rekursion selbst.

Zwei Schlussfolgerungen folgen:

1. **Die Rekursion wurde tatsächlich in die Distanzprüfung eingesetzt**, nicht ausgelassen. Ihre direkteste Radius-/Phasenprojektion ist nahe (n=0) linear in der Phase, verfehlt aber den Hoch-(z)-Verlauf; die Normierung der Phase auf eine physikalische Beobachterdistanz bleibt zusätzlich offen.
2. **Die fehlende Information ist jetzt präziser:** Es fehlt nicht die Rekursion, sondern die physikalische Abbildung vom Rekursions-/Toruszustand auf die beobachterprojizierte Distanz (d) und die effektive Weglänge (L_{\rm eff}). Eine alternative Zuordnung muss aus der räumlichen Feld-/Projektionsgleichung folgen. Sie darf nicht nachträglich so gewählt werden, dass sie DESI trifft.

Die Rechnung wurde mit `massenlauf_projektionspruefung.py` reproduziert. Das Skript verwendet für diese Kandidatenprüfung nur die sechs berichteten DESI-AP-Werte und diagonalen Fehler; der Fit ist ein Falsifikationstest der Zuordnung, kein unabhängiger Theorieparameterfit.

### Rechenschritt 3: Die vorhandene Massenfeldgleichung auf dem Torus

Die A142-Gleichung für das kosmische Hintergrundprofil lautet
\[
\nabla^2m=4\pi G\rho_0m+\Lambda_Tm,\qquad \Lambda_T=-4\pi G\rho_0.
\]
Einsetzen zeigt unmittelbar
\[
\nabla^2m=0.
\]
Auf einem kompakten, zusammenhängenden flachen Torus ohne Rand ist jede glatte harmonische Funktion konstant. Das folgt durch Multiplikation mit \(m\), Integration und partielle Integration:
\[
0=\int_{T^3}m\nabla^2m\,dV=-\int_{T^3}|\nabla m|^2dV
\quad\Longrightarrow\quad \nabla m=0.
\]
Damit liefert der **homogene Hintergrund allein** keinen räumlichen Massenlauf und folglich in dieser Gleichung auch keinen distanzabhängigen Wegüberschuss. Das ist kein Widerlegungsbefund für das FFGFT-Feldmodell; es zeigt exakt, dass zur kosmologischen Wegwirkung ein inhomogener Quellanteil oder eine separate räumliche Feldkopplung benötigt wird.

A142 gibt zugleich mehr als eine bloße Existenzbehauptung: Für eine vorgegebene glatte inhomogene Dichte \(\rho(\mathbf x)\) wird \(m\) als positives unterstes Eigenprofil von
\[
\bigl[-\nabla^2+4\pi G\rho(\mathbf x)\bigr]m=\lambda_0m,
\qquad \Lambda_T=-\lambda_0
\]
bis auf Normierung festgelegt **[B, bedingt auf vorgegebene \(\rho\)]**. Es ist also nicht richtig, dass gar keine Bewegungsgleichung vorhanden wäre. Offen bleibt die für die Leitfrage entscheidende Eingabe: welches kosmologische \(\rho(\mathbf x)\) in FFGFT gilt, und nach welcher Projektionsregel wird das resultierende Profil \(m(\mathbf x)\) in die Metrikfunktion \(f\) aus A040 übersetzt? A040 setzt \(g_{\mu\nu}=\eta_{\mu\nu}(1+\xi f)\), markiert diese konforme Form als **[SETZUNG]** und verlangt nur, dass \(f\) beschränkt ist. A075 lässt die geometrischen Funktionen \(f(\vartheta)\) und \(k^{\mu\nu}(\vartheta)\) ausdrücklich unge-schlossen **[S]**. Die Kette \(\rho\to m\to f\) ist folglich nicht durch die bisher genannten Gleichungen geschlossen.

#### Zusammenhang mit der Weglängenrechnung

Für eine gegebene räumliche Einschränkung \(f(\mathbf x)\) ergibt die A040-Metrik in erster Ordnung
\[
L_{AB}=d_{AB}+\frac{\xi}{2}\int_0^{d_{AB}}f(\mathbf x_{AB}(s))\,ds+O(\xi^2),
\qquad
z_{AB}=\frac{L_{AB}-d_{AB}}{d_{AB}}
=\frac{\xi}{2}\bar f_{AB}+O(\xi^2).
\]
Diese Gleichung berechnet den Wegzuwachs **aus einem bereits gegebenen Feldprofil**. Für ein homogenes \(f=f_0\) sagt sie \(z=\xi f_0/2+O(\xi^2)\), unabhängig von \(d\); sie kann daher den lokalen Korpusgrenzfall \(z\simeq d/R_H\) nicht erzeugen. Dafür muss der Sichtlinienmittelwert selbst mit der Distanz variieren:
\[
\bar f_{AB}(d)\simeq \frac{2d}{\xi R_H}\quad (d\ll R_H).
\]
Mit \(\xi=4/30000\) und der zuvor verwendeten kalibrierten Skala \(R_H=4486{,}568\,\mathrm{Mpc}\) ist der erforderliche Anstieg \(2/(\xi R_H)=3{,}34331\,\mathrm{Mpc}^{-1}\). Diese Zahl ist eine **abgeleitete Anforderung** an das Profil, keine Vorhersage des Korpus. Das lineare Beispiel \(\bar f(d)=3{,}34331d/\mathrm{Mpc}\) ergäbe bei 1, 10, 100 und 500 Mpc die Mittelwerte 3,343; 33,43; 334,3 und 1671,7. Entsprechend steigt \(\xi\bar f\) von 0,000446 auf 0,223. Die A040-Metrik darf daher nicht unbesehen in erster Ordnung bis zu großen Distanzen extrapoliert werden: Die lokale Normierung ist kontrolliert, für den DESI-Bereich braucht es die vollständige nichtlineare Mehrskalenmetrik.

Die Gleichung zeigt auch, warum „die Bahn richtet sich nach dem Raum“ und „beobachtet wird eine Gerade“ zusammenpassen: Die innere Geodäte wird vom Feld bestimmt; die beobachterprojizierte Verbindung ist die Endpunktgerade. Weil A040s Metrik keine Wellenlänge enthält, ist dieselbe Geometrie für alle Wellenlängen achromatisch **bedingt [B]**. Das entscheidet die Frage nach chromatischer Ablenkung, aber bestimmt nicht den Wert von \(\bar f_{AB}(d)\).

#### Was ist damit jetzt rechnerisch entschieden?

1. Der homogene Torus-Hintergrund mit A142s angegebener Auslöschung hat konstantes \(m\); er erzeugt allein keinen distanzabhängigen Effekt.
2. Eine vorgegebene inhomogene Materiedichte wählt ein Massenprofil als Eigenwertproblem aus. Dieser mathematische Auswahlmechanismus ist im Korpus bereits vorhanden.
3. Der Korpus spezifiziert für die kosmologische Anwendung noch nicht die konkrete Quelldichte samt FFGFT-Projektionsbedeutung und nicht die Abbildung dieses Eigenprofils in \(f\). Dies ist die präzise offene Stelle, kein pauschal fehlendes Feldmodell.
4. Die fraktale Skalenrekursion kann diese Eingaben nicht stillschweigend liefern: R167 klassifiziert den Faktor 100 als motivierte **[SETZUNG] mit drei unabhängigen Stützen**, nicht als beliebige oder unmotivierte Annahme. A050 liefert keinen ausgezeichneten Rekursionsindex für eine physikalische Distanz.
5. Eine sinnvolle nächste Vorwärtsrechnung benötigt daher genau zwei festgelegte Objekte: eine FFGFT-Quellregel \(\rho_{\rm FFGFT}(\mathbf x)\) für den kosmologischen Hintergrund und eine geometrische Abbildung \(f=\mathcal P[m,\xi_n]\). Danach kann das Eigenproblem gelöst, der Sichtlinienmittelwert integriert und \(z(d)\) ohne DESI-Rückfit berechnet werden. Ohne diese Angaben wäre jede konkrete neue \(z(d)\)-Zahl ein Zusatzansatz, keine aus dem Korpus abgeleitete Lösung.

### Präzisierung zum Status der Zahl 100

Die Zahl 100 ist **mehr als eine bloße, unbegründete Setzung**. Das Korrekturregister R167 nennt drei strukturelle Stützen:

1. **Eingefrorene Rekursion und Schließung:** Mit \(\xi=1/7500\) wird \(1/\xi=100\cdot75\). Für die Rekursion mit eingefrorenem \(\xi\) ergibt das 75 Umläufe; nach dem Schließungskomma folgt \(K_{\rm frak}=74/75=1-100\xi\) (Dok. 300, 381; A040).
2. **D4-Packungsdichte:** \((75/74)^{36}=1{,}6213007\) liegt rund \(0{,}010\,\%\) über \(16/\pi^2=1/\Delta(D_4)=1{,}6211389\) (Dok. 311, 315). Dok. 311 vergleicht auch die 3D-FCC-Alternative; ihr bester ganzzahliger Exponent ist 22 und weicht rund \(0{,}514\,\%\) ab.
3. **Rekursionstiefe bis \(1/\varphi\):** Dok. 275 gibt \(k^*=\ln(\varphi)/\xi\approx3608{,}5\); das Hundertstel davon liegt bei \(36{,}09\), nahe dem ganzzahligen Exponenten 36 (A270).

Diese Stützen machen 100 zu einer **motivierten, mehrfach konsistenten Strukturwahl**. Die offizielle Kennzeichnung bleibt dennoch **[SETZUNG]**: Das Korrekturregister sagt ausdrücklich, dass die Vorwärtsherleitung fehlt. A050 enthält noch älteren Wortlaut, wonach der Faktor 100 in A040 hergeleitet sei; für den heutigen Status ist die spätere, datierte Korrektur R167 maßgeblich, die diese frühere Einstufung ausdrücklich neu klassifiziert. Zudem ist die dritte Stütze wegen der Wahl des Hundertstels nicht selbst schon ein Beweis, und die D4-Übereinstimmung ist laut Dok. 315/A270 eine Koinzidenz ohne Vorwärtsherleitung. Die korrekte Aussage ist daher weder „100 ist beliebig angenommen“ noch „100 ist mathematisch aus der Theorie bewiesen“, sondern: **100 ist durch mehrere geometrische und rekursive Beziehungen stark motiviert; die Beziehungen stützen die Auswahl, ersetzen aber die fehlende Herleitung nicht.** Der kleine Rest zwischen \(74/75\) und dem aus \(\alpha\) bestimmten Wert bleibt nach R135 zusätzlich offen.

Für die Rotverschiebungsrechnung ist diese Stützung relevant, aber nicht ausreichend: Selbst wenn man 100 als gut motivierte strukturelle Wahl übernimmt, bestimmt sie weder die kosmologische Quelldichte \(\rho(\mathbf x)\) noch die Abbildung des Torus-/Massenprofils in A040s räumliches \(f(\mathbf x)\). Damit wird die Rekursionsstruktur ernster berücksichtigt, ohne aus ihr eine noch nicht vorhandene Distanz-Projektionsregel abzuleiten.

### Casimir-Vakuum und kosmologische Quelle: Korpusabgleich

Der Korpus enthält tatsächlich einen kosmologischen Kandidaten für eine Vakuumdichte. Dok. 091/279 und A260 schreiben
\[
\rho_{\rm vac}^{\rm T0}=\rho_{\rm CMB}
=\frac{\xi\hbar c}{L_\xi^4},
\qquad
L_\xi=\left(\frac{15\xi}{\pi^2}\right)^{1/4}
\frac{\hbar c}{k_BT_{\rm CMB}}.
\]
Dok. 279 leitet \(L_\xi\) aus der gemessenen CMB-Temperatur ab. R136 stuft den daraus gebildeten Casimir-CMB-Vergleich ausdrücklich als **[S] Skalenaussage, keinen Messbeleg** ein: Das Verhältnis wird zur Identität, weil \(L_\xi\) aus derselben CMB-Dichte bestimmt wird. R175 hält für die Casimir-Hubble-Brücke den Exponenten und Vorfaktor weiterhin für nicht vorwärts hergeleitet. A260 führt die Behandlung selbst als **[SETZUNG]** ein.

Mit \(T_{\rm CMB}=2{,}72548\,{\rm K}\) und \(\xi=4/30000\) ergibt die Rechnung \(L_\xi\simeq100{,}24\,\mu{\rm m}\) und \(\rho_{\rm vac}^{\rm T0}\simeq4{,}17\times10^{-14}\,{\rm J\,m^{-3}}\), entsprechend \(\rho_{\rm vac}/c^2\simeq4{,}64\times10^{-31}\,{\rm kg\,m^{-3}}\). Das ist eine **homogene Energiedichte**, keine bereits bestimmte Gesamtmasse des Universums. Eine Gesamtmasse würde zusätzlich ein festgelegtes räumliches Volumen \(V\) und die Identifikation \(M=E/c^2=\rho V/c^2\) voraussetzen. Dok. 279 betont gerade, dass \(R_H=c/H_0\) weder die Größe des Universums noch der beobachtbare Horizont ist; deshalb wird hier kein willkürliches Volumen eingesetzt.

Der Labor-Casimirwert zwischen idealen Platten ist
\[
|\rho_{\rm Casimir}(d)|=\frac{\pi^2\hbar c}{720d^4}.
\]
Bei \(d=L_\xi\) beträgt er rund \(4{,}29\times10^{-12}\,{\rm J\,m^{-3}}\), also etwa \(102{,}8\) mal \(\rho_{\rm CMB}\). Das ist ein randbedingungsabhängiger lokaler Effekt; er ist nicht ohne Weiteres die gleichmäßige kosmologische Quelldichte.

Eine zweite, torusnähere Verbindung steht in Dok. 091/R131 und Dok. 312: Die regularisierte Vakuumenergie hängt vom Modengitter ab; Dok. 312 gibt für einen masselosen periodischen Boson-Freiheitsgrad im Zyklus \(E_C=-\pi\hbar c/(6L)\) an. Das ist zunächst **Energie pro Zyklus und Freiheitsgrad**, noch keine dreidimensionale Energiedichte. Dafür braucht man das vollständige räumliche Modengitter, sämtliche bosonischen und fermionischen Randbedingungen und deren Nettozählung. Dok. 312 zeigt die Bedeutung dieser fehlenden Modenzählung selbst: Ab \(N_{\rm Casimir}\ge12N_k\) kippt das dortige Stabilisierungsspielzeugmodell.

**Einsetzen in A142:** Falls man die homogene T0-Vakuumdichte als A142-Quellterm identifiziert, \(\rho_0=\rho_{\rm vac}^{\rm T0}\), und den in A142 angegebenen Hintergrundterm \(\Lambda_T=-4\pi G\rho_0\) verwendet, gilt
\[
\nabla^2m=(4\pi G\rho_0+\Lambda_T)m=0.
\]
Auf dem kompakten flachen Torus folgt daraus ein konstantes \(m\). Der Casimir/CMB-Kandidat kann damit den **homogenen Hintergrund** in A142 belegen, erzeugt in dieser Form aber keinen räumlichen Massenlauf und keine distanzabhängige Wegverlängerung. Für einen nichtkonstanten Beitrag müsste man die räumlich variierende Modenenergie des tatsächlichen FFGFT-Trägers bestimmen und zeigen, wie sie in A142s \(\rho(\mathbf x)\) eingeht; die Identifikation \(\rho_{\rm vac}^{\rm T0}\equiv\rho_{\rm source}^{A142}\) selbst ist im Korpus nicht ausgesprochen.

**Neu gewonnene Verbindung:** Die Casimir-Torusrechnung kann grundsätzlich mehr leisten als eine Analogie: Ihr regulierter Spektralwert könnte die Vakuumquelle liefern. Zusammen mit Dok. 403/398s Quellenregel müsste diese Quelle aber modengebunden statt als klassische räumliche Wolke angesetzt werden. Die mathematische Kette ist damit präzisiert zu
\[
\text{Torus-Modengitter und Randbedingungen}
\longrightarrow E_C^{\rm reg}
\longrightarrow \rho_C(\mathbf x)
\longrightarrow \rho^{A142}(\mathbf x)
\longrightarrow m(\mathbf x)
\longrightarrow L_{\rm eff}(A,B).
\]
Der Korpus enthält Bausteine für \(E_C^{\rm reg}\), den homogenen Kandidaten \(\rho_{\rm CMB}\), A142s Eigenwertproblem und die Modenquellenregel. Offen bleibt die gemeinsame Quellenidentifikation samt räumlicher Projektion. Prüfwerte und Formeln sind in massenlauf_casimir_quelle.py reproduzierbar.

#### Was das A075-Modenspektrum räumlich hergibt

A075 gibt für den flachen \(T^3\)-Anteil Fouriermoden \(\phi_{\mathbf k}(\mathbf x)=V^{-1/2}e^{i\mathbf k\cdot\mathbf x}\), mit \(\mathbf k=(2\pi/L_T)\mathbf n\) und \(\mathbf n\in\mathbb Z^3\). Somit gilt punktweise \(|\phi_{\mathbf k}(\mathbf x)|^2=1/V\). Für eine endliche Auswahl freier bosonischer Moden ist die Nullpunktsdichte daher
\[
\rho_C(\mathbf x)=\sum_{\mathbf k,s}\frac{\hbar\omega_{\mathbf k,s}}2|\phi_{\mathbf k,s}(\mathbf x)|^2
=\frac1{2V}\sum_{\mathbf k,s}\hbar\omega_{\mathbf k,s},
\]
also räumlich konstant. Zeta-Regularisierung ändert den Zahlenwert der Summe, aber nicht diese Konstanz, solange Träger, Spektrum und Randbedingungen translationsinvariant bleiben. Das ist **[B] bedingt auf die freie Fourierbasis**. A075s zusätzliche Kugelflächenfaktoren bilden laut der dortigen Korrektur ohne eigenes Winkelmaß keine Torusbasis und dürfen deshalb keine Ortsabhängigkeit begründen.

Das ist ein konkretes Ergebnis: Die Casimir-Energie des homogenen periodischen Grundzustands ist kein räumliches Profil. Sie kann als homogener Beitrag in A142s \(\rho_0\) stehen; mit \(\Lambda_T=-4\pi G\rho_0\) fällt dieser Hintergrundterm heraus. Um damit einen Massenlauf \(m(\mathbf x)\) oder eine Wegverlängerung entlang einer Sichtlinie zu erhalten, braucht es eine Inhomogenität, etwa eine räumlich variierende Metrik, eine nichttriviale Modenbesetzung oder einen nichttranslationsinvarianten Träger. Welche davon in der kosmologischen FFGFT-Lösung gilt, bestimmen die geprüften Quellen nicht.

#### Vollständigkeit der Casimirzahl

Eine vollständige Zahl für \(E_C^{\rm reg}\) lässt sich aus dem heutigen Modenkatalog noch nicht eindeutig einsetzen. A075 liefert eine korrigierte Grundperiode und ein räumliches Impulsraster, aber die Geometriefunktionen im Lagrangian sind nicht hergeleitet; außerdem fehlt in der kosmologischen Anwendung die komplette Nettoliste bosonischer und fermionischer Freiheitsgrade samt Randbedingungen. Dok. 312 weist darauf hin, dass diese Nettomodenzählung für Vorzeichen und Stabilität entscheidend ist. R131 schließt die Zeta-Regularisierung für ein festgelegtes \(D_4\)-Gitter, nicht automatisch für das vollständige physikalische FFGFT-Feldinventar.

Die mikroskopische Torusperiode \(L_T=\ell_P/\xi\) aus A075 darf nicht ohne Herleitung mit dem kosmologischen Zyklus \(L^*=2\pi R_H\) aus Dok. 312 gleichgesetzt werden. Das sind unterschiedliche im Korpus geführte Skalen. Eine Gesamtmasse \(M=\rho V/c^2\) kann daher weiterhin nicht eindeutig berechnet werden: Das räumliche kosmische Volumen ist nicht festgelegt.

**Stand nach dieser Rechnung:** Die räumliche Form des homogenen Casimirgrundzustands ist bestimmt (konstant), auch wenn sein vollständiger Nettozahlenwert offen bleibt. Damit ist ausgeschlossen, dass allein die homogene Torus-Nullpunktsenergie A142s gesuchten räumlichen Massenlauf erzeugt. Als nächster entscheidender Input fehlt die im FFGFT kosmologisch geltende Inhomogenität samt Quellenregel und Projektion auf \(f(\mathbf x)\).

### Zusammenführung der vorhandenen kosmologischen Projektionsregeln

Eine wichtige Präzisierung: Die **Ausleseregel von einem gegebenen Massenprofil zur Rotverschiebung fehlt nicht**. Dok. 392 schreibt in der Massenlesart
\[
g_{\mu\nu}=\Omega^2(\eta)\eta_{\mu\nu},\qquad
\Omega(\eta)=\frac{m(\eta)}{m_{\rm ref}},\qquad
1+z=\frac{m_{\rm obs}}{m_{\rm em}}.
\]
Für einen radialen Nullweg der konform flachen Metrik gilt \(ds^2=0\), also \(d\chi=c\,d\eta\). Definiert man die statische Koordinatenentfernung der Quelle durch \(d_{\rm coord}=c(\eta_{\rm obs}-\eta_{\rm em})\), folgt ohne Friedmann-Entfernungszuordnung unmittelbar
\[
\boxed{\;
1+z(d_{\rm coord})=
\frac{m(\eta_{\rm obs})}
{m\!\left(\eta_{\rm obs}-d_{\rm coord}/c\right)}
\; } \qquad \textbf{[B] bedingt auf die Massenlesart aus Dok. 392.}
\]
Das ist die vorhandene Massenlesart-Projektion eines vorgegebenen Profils auf \(z\); in dieser Umformung ist keine \(\Lambda\)CDM-Entfernungswertetabelle eingesetzt. Der Nullweg bleibt in konformen Koordinaten gerade. Die Rotverschiebung entsteht in dieser Massenlesart durch das Verhältnis der bei Emission und Beobachtung geltenden Massen-/Taktmaßstäbe. Diese Beziehung ist jedoch selbst keine unabhängige FFGFT-Vorhersage des Verlaufs: Dok. 392 stellt ausdrücklich die konforme Äquivalenz zum flachen Friedmann-Modell her und zitiert die bekannte Verhältnisform. Das vermeidet, die widerlegte reine Photon-Wegverlängerung als vollständigen kosmischen Mechanismus zu verwenden (R174), beseitigt aber nicht die Frage nach einer nativen FFGFT-Herleitung von \(m(\eta)\).

Der lokale Grenzfall folgt durch Taylorentwicklung, nicht durch ein kosmologisches Expansionsmodell. Für \(m'_{\rm obs}=dm/d\eta|_{\eta_{\rm obs}}>0\):
\[
m(\eta_{\rm obs}-d/c)
=m_{\rm obs}-m'_{\rm obs}\frac d c+O(d^2),
\qquad
z(d)=\frac{m'_{\rm obs}}{m_{\rm obs}}\frac d c+O(d^2).
\]
Damit ist der lokale Rotverschiebungskoeffizient der logarithmische Massenanstieg \(m'_{\rm obs}/m_{\rm obs}\). In der üblichen Schreibweise \(z\simeq H_{\rm eff}d/c\) wäre \(H_{\rm eff}=m'_{\rm obs}/m_{\rm obs}\); in der FFGFT ist das ein Profilkoeffizient, keine Expansion des statischen Raums. Der Korpuswert für die zugehörige Skala ist nach P39 kalibriert; diese Umformung macht ihn nicht zu einer unabhängigen Vorhersage.

A040s konforme Fraktalmetrik kann mit der Massenmetrik identifiziert werden, **falls beide denselben kosmologischen Metriksektor beschreiben**:
\[
1+\xi f(\mathbf x)=\Omega^2(\mathbf x)
=\left(\frac{m(\mathbf x)}{m_{\rm ref}}\right)^2,
\qquad
f(\mathbf x)=\frac{(m/m_{\rm ref})^2-1}{\xi}.
\]
Das ist eine algebraische Zuordnung **[B, unter der genannten Identifikation]**, aber keine unabhängige Herleitung von \(f\) oder \(m\). Für kleine \(\delta m/m_{\rm ref}\) wird \(f\simeq2\,\delta m/(\xi m_{\rm ref})\). Die A040-Weglängenformel kann dann die räumliche Maßstabsänderung entlang einer Sichtlinie berechnen. Sie darf jedoch nicht ein zweites Mal als \(1+z=L_{\rm eff}/d\) zur vollen Rotverschiebung erklärt werden: R174/R392 sagen, dass reine Wegverlängerung am Photon allein die Lichtkurven-, Temperatur- und Tolman-Tests verfehlt. Im vollständigen Massenbild laufen Uhren und Maßstäbe mit.

Diese Identifikation ist **nicht automatisch perturbativ zulässig**: Bei \(z=1\) wäre \(m_{\rm em}/m_{\rm obs}=1/2\), also \(\xi f=(1/2)^2-1=-3/4\). Das ist keine kleine Korrektur von Ordnung \(\xi\). A040s fraktale Metrik kann daher nicht ohne zusätzliche Begründung als dieselbe globale Massenmetrik eingesetzt werden. Die oben verwendete \(m\mapsto z\)-Regel kommt direkt aus Dok. 392; die Gleichsetzung mit A040 ist nur eine bedingte geometrische Brücke.

**Was die Zusammenführung löst:** Die Projektionsabbildung \(m(\eta)\mapsto z(d_{\rm coord})\) ist jetzt explizit und benötigt keine \(\Lambda\)CDM-Entfernungswerte. Sie gibt auch den lokalen Grenzfall vor.

**Was sie nicht löst:** Es fehlt weiterhin das native Massenprofil \(m(\eta)\), also die Funktion, die in die eingerollte Koordinate \(\theta\) beziehungsweise in die Torusmoden eingesetzt werden muss. Dok. 295 liefert Rekursions-/Phasenbeziehungen, aber A050 zeichnet keine physikalische Distanz oder Beobachtungsepoche als Rekursionstiefe aus. A283 beschreibt den Massenlauf qualitativ. Dok. 404 zeigt, dass die einfache periodisch-spiegelsymmetrische Halbzyklusannahme am heutigen Endpunkt \(m'(0)=0\) und damit \(H_{\rm eff}=0\) erzwingt; sie kann das benötigte lokale Gefälle nicht liefern. Die anderen Kandidatenprojektionen wurden nur unter ihren jeweiligen Zusatzannahmen ausgeschlossen. Ein vollständiges \(m(\theta)\) aus Torusdynamik, das gleichzeitig die lokale Normierung und den beobachteten Hochrotverschiebungsverlauf erzeugt, ist in diesen Quellen noch nicht angegeben.

Die präzise offene Kette lautet deshalb nicht mehr „keine Projektion vorhanden“, sondern
\[
\text{Torus-/Feldgleichungen}
\longrightarrow m(\theta)\ \text{mit festgelegter Epoche und Stufenabbildung}
\longrightarrow \eta(\theta)
\longrightarrow m\!\left(\eta_{\rm obs}-d/c\right)
\longrightarrow z(d).
\]
Die letzte Abbildung auf \(z\) und der lokale Taylorgrenzfall sind hergeleitet; die Auswahl der Funktion \(m(\theta)\) sowie die Abbildung \(\theta\leftrightarrow\eta\leftrightarrow d\) bleiben **[S]**. Außerdem ist \(d_{\rm coord}=c\Delta\eta\) zunächst eine statische Koordinatenentfernung. Für einen direkten BAO/AP-Vergleich braucht man zusätzlich die FFGFT-eigene Zuordnung dieser Koordinaten zu beobachteten Winkel- und Radialmaßen samt Referenzlineal. Genau diese Profil- und Beobachterzuordnung ist der nächste fehlende Schritt, nicht ein neuer kosmologischer Mechanismus.

#### Kurzfassung in einfachen Worten

Die FFGFT-Projektionsregel ist vorhanden: Kennt man die Masse des Feldes bei der Aussendung und beim Empfang, kann man daraus die Rotverschiebung berechnen. **Die Regel zum Umrechnen ist also nicht mehr das Problem.** Offen ist die FFGFT-eigene Rechnung, die das Massenprofil entlang der kosmologischen Geschichte aus den Torusmoden bestimmt. Ohne dieses Profil lässt sich noch keine neue Rotverschiebungskurve aus der FFGFT berechnen. Kurz: **Die Rechenvorschrift steht; das FFGFT-Massenprofil, das eingesetzt werden muss, ist noch herzuleiten.**

### Diskreter Massenlauf aus Rekursion und Zeit-Masse-Dualität

Der Korpus legt einen Teil dieses Profils bereits diskret fest. A050/Dok. 295 verwenden
\[
\xi_{n+1}=\xi_n(1-100\xi_n),\qquad K_n=1-100\xi_n,
\]
und die Zeit-Masse-Dualität gibt für einen Schritt \(T_{n+1}=K_nT_n\), \(m_{n+1}=m_n/K_n\) an. Da zugleich \(\xi_{n+1}=K_n\xi_n\), folgt exakt
\[
\boxed{m_{n+1}\xi_{n+1}=m_n\xi_n,\qquad
\frac{m_n}{m_0}=\frac{\xi_0}{\xi_n}.}
\]
Das ist eine **diskrete Profilgleichung [B]**, bedingt auf die Rekursion und den im Korpus angegebenen inversen Zeitschritt. Weil \(100\) nach R167 eine motivierte **[SETZUNG]** ist, gilt die konkrete numerische Folge bedingt auf diese Strukturwahl.

Mit der asymptotischen Lösung \(\xi_n\simeq[100(n+75)]^{-1}\) wird daraus
\[
\frac{m_n}{m_0}\simeq\frac{n+75}{75}.
\]
Dok. 295 hat zugleich \(D(n)\simeq\ln(1+n/75)\), \(\beta=2\pi D\) und \(\rho=75+n\). Daher folgt asymptotisch
\[
\frac{m}{m_0}\simeq\frac{\rho}{75}\simeq e^{\beta/(2\pi)}.
\]
Die algebraische Profilbeziehung \(m(\beta)\) ist damit aus der Rekursion und Dualität nachvollziehbar; das Prüfskript massenlauf_massprofil_rekursion.py vergleicht sie mit der exakten Rekursion. Für \(n=1,10,100,1000\) beträgt \(m_n/m_0\) numerisch \(1{,}01351;\,1{,}13503;\,2{,}34475;\,14{,}36895\). Der Vergleich mit \(e^{D(n)}\) weicht bei \(n=1000\) um etwa \(0{,}63\,\%\) ab: Die Spiralform ist die asymptotische Näherung aus Dok. 295, nicht die exakte endliche Rekursionsformel.

Das ist **noch nicht \(m(\eta)\)**. Der Korpus bestimmt hier \(m_n\) gegen den internen Rekursionsindex \(n\) beziehungsweise die Spiralphase \(\beta\). Er legt nicht fest, welche physikalische konforme Zeitspanne \(d\eta_n\) zu einem Rekursionsschritt gehört. A050 sagt ausdrücklich, dass kein physikalischer Ableseindex ausgezeichnet ist; Dok. 295 nennt die Zeitachse selbst eine Projektion der gekoppelten Windung. Ohne eine unabhängige Zuordnung \(n\leftrightarrow\eta\) kann man die Profilgleichung nicht in die Rotverschiebungsprojektion
\[
1+z(d)=\frac{m(\eta_{\rm obs})}{m(\eta_{\rm obs}-d/c)}
\]
einsetzen. Eine lineare Zuordnung \(\beta\propto\eta\) würde die einfache Exponentialprojektion liefern, die im Korpus bereits als **[X]** verworfen ist. Die diskrete Massenrelation ist somit ein echter Zwischenschritt, aber keine fertige beobachtbare \(m(\eta)\)-Vorhersage.

Die numerische Konstante \(2/(\xi R_H)\) und der homogene Grenzfall sind mit `massenlauf_feldgleichung.py` reproduzierbar. Das Programm prüft nur die Algebra und Einheiten dieser bedingten Rechnung; es ersetzt keine noch fehlende Quelldichte oder Projektionsregel.

### Konsistenzprüfung gegen ein importiertes flaches Materie-Λ-Referenzmodell

Zur Prüfung, ob das bereits diskret bestimmte Profil mit einer etablierten kosmologischen Referenzdarstellung verträglich parametrisiert werden kann, wird hier das in Dok. 404 verwendete flache Referenzmodell mit \(\kappa=2{,}10\), \(\Omega_m=1-\kappa/3=0{,}30\) und \(\Omega_\Lambda=\kappa/3=0{,}70\) eingesetzt:
\[
E(z)=\frac{H(z)}{H_0}=\sqrt{\Omega_m(1+z)^3+\Omega_\Lambda},\qquad
u(z)=H_0(\eta_0-\eta)=\int_0^z\frac{dz'}{E(z')}.
\]
Die Massenlesart aus Dok. 392 setzt in dieser konformen Darstellung \(m(z)/m_0=a(z)/a_0=1/(1+z)\). Die Zeit-Masse-Dualität liefert dann für Taktperioden und Compton-Skalen die inversen Verhältnisse \(T(z)/T_0=\bar\lambda_C(z)/\bar\lambda_{C,0}=1+z\), sofern dieselbe lokale Masse jeweils den Takt beziehungsweise die Compton-Skala bestimmt. Das ist algebraisch konsistent mit der Massenlesart und achromatisch; es ist keine eigenständige FFGFT-Herleitung der Referenzfunktion \(m(z)\).

Für die AP-Größe gilt im Referenzmodell \(D_M/D_H=uE(z)\). Die folgende Tabelle wurde mit 20\,000 Simpson-Intervallen pro Integral berechnet. Die AP-Beobachtungswerte und Unsicherheiten sind die sechs in `massenlauf_lambda_konsistenz.py` dokumentierten DESI-Punkte, wie sie im Dok.-404-Vergleich verwendet werden.

| \(z\) | \(u\) | \(m/m_0\) | \(T/T_0=\bar\lambda_C/\bar\lambda_{C,0}\) | \(E(z)\) | \((D_M/D_H)_{\Lambda}\) | DESI AP | \(e^{-u}\) | Abweichung von \(m/m_0\) bei \(m/m_0=e^{-u}\) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,510 | 0,448603 | 0,662252 | 1,510 | 1,316391 | 0,590537 | 0,622 ± 0,017 | 0,638519 | −3,584 % |
| 0,706 | 0,589132 | 0,586166 | 1,706 | 1,479717 | 0,871748 | 0,892 ± 0,021 | 0,554809 | −5,350 % |
| 0,934 | 0,733212 | 0,517063 | 1,934 | 1,694153 | 1,242173 | 1,223 ± 0,019 | 0,480364 | −7,098 % |
| 1,321 | 0,938045 | 0,430849 | 2,321 | 2,109739 | 1,979030 | 1,948 ± 0,045 | 0,391392 | −9,158 % |
| 1,484 | 1,012016 | 0,402576 | 2,484 | 2,301755 | 2,329412 | 2,386 ± 0,136 | 0,363486 | −9,710 % |
| 2,330 | 1,312884 | 0,300300 | 3,330 | 3,431882 | 4,505663 | 4,518 ± 0,097 | 0,269043 | −10,409 % |

Mit den angegebenen sechs AP-Punkten ergibt das übernommene Referenztemplate \(\chi^2=6{,}0383\). Dies reproduziert den Dok.-404-Referenzvergleich numerisch (**[K] Reproduktion eines Referenzfits**), ist aber kein unabhängiger FFGFT-Test: Sowohl \(\kappa\) als auch die Zuordnung des AP-Ausdrucks stammen aus dem Referenzmodell.

Ein bedingter Test der Spiralphase entsteht, wenn man zusätzlich \(u=\beta/(2\pi)\) identifiziert. Die asymptotische Spiralform würde dann ein exponentielles Massenprofil \(m/m_0=e^{-u}\) für die rückwärts laufende Zeitrichtung verlangen. Die Tabelle zeigt gegenüber dem importierten Referenzprofil eine Abweichung bis etwa 10,4 % beim höchsten Punkt. Das ist ein **bedingter Konsistenzbefund**, keine Widerlegung der diskreten Rekursion: Der Korpus leitet die Identifikation \(u=\beta/(2\pi)\) nicht her, und die endliche Rekursion ist ohnehin nicht exakt exponentiell. Eine Anpassung des Profils an diese sechs AP-Punkte wäre lediglich eine Λ-konditionierte Rekonstruktion; sie könnte keine unabhängige FFGFT-Projektionsregel bestätigen.

Auch die gelegentlich naheliegende Gleichsetzung von A040s Faktor und der globalen Massenmetrik lässt sich quantitativ einordnen. Unter der **zusätzlichen** Identifikation \(1+\xi f=(m/m_0)^2\) erhält man \(\xi f=(m/m_0)^2-1\). Für die sechs Zeilen reicht dies von \(-0{,}561\) bis \(-0{,}910\); bei \(\xi=4/30000\) entspricht das \(f\approx-4{,}211\times10^3\) bis \(-6{,}824\times10^3\). Der Korrekturterm wäre also nicht klein. Das zeigt, dass diese Identifikation nicht als perturbative A040-Näherung behandelt werden darf; es beweist keine Unverträglichkeit, solange nicht gezeigt ist, dass beide Dokumente denselben globalen Metrikfaktor meinen.

Das vollständige Rechenprotokoll einschließlich Simpson-Integration und sämtlicher Tabellenwerte steht in `massenlauf_lambda_konsistenz.py`. Der Prüfstatus ist damit präzise: **Die massenbasierte Projektionsform ist algebraisch mit der Λ-Referenzdarstellung konsistent; die Referenzdaten bestimmen ein mögliches Profil, aber nicht dessen native FFGFT-Dynamik.** Für eine unabhängige Vorhersage fehlen weiterhin eine aus Torus-/Feldgleichungen bestimmte Zuordnung der Rekursionsepoche zu \(\eta\) und eine FFGFT-eigene Definition des beobachteten AP-Lineals.

### Lokale MOND-Grenze bei konstanter baryonischer Masse

Die kosmologische Massenlesart und die Galaxienrotation sind getrennte Rechnungen. Für die Rotationskurve wird die baryonische Gesamtmasse einer isolierten Galaxie als zeitlich konstant behandelt. Man benötigt dafür keine kosmische Expansion und keinen kosmologischen Massenlauf. Der FFGFT-Korpus schlägt als lokale Niedrigbeschleunigungs-Gleichung die MOND-artige Feldgleichung vor (Dok. 201, §4.3/§5.2; in Dok. 308 numerisch geprüft):
\[
\boldsymbol\nabla\!\cdot\!\left[\mu\!\left(\frac{|\boldsymbol\nabla\Phi|}{a_0}\right)
\,\boldsymbol\nabla\Phi\right]=4\pi G\rho_b.
\]
Für eine stationäre, kugelsymmetrische Quelle mit konstanter Gesamtmasse \(M_b\), außerhalb der baryonischen Materie, integriert man über eine Kugel vom Radius \(r\). Der Gaußsatz ergibt
\[
4\pi r^2\mu(a/a_0)a=4\pi G M_b,
\qquad a=|\boldsymbol\nabla\Phi|,
\qquad a_N=\frac{GM_b}{r^2},
\]
also
\[
\mu(a/a_0)a=a_N.
\]
Im Deep-MOND-Regime ist \(a\ll a_0\) und \(\mu(x)\to x\). Daher
\[
\frac{a}{a_0}a=\frac{GM_b}{r^2}
\quad\Longrightarrow\quad
a(r)=\frac{\sqrt{GM_ba_0}}{r}.
\]
Für eine Kreisbahn gilt \(a=v^2/r\), folglich
\[
\boxed{v(r)^4=GM_ba_0},\qquad
\boxed{v(r)=(GM_ba_0)^{1/4}=\text{konstant}.}
\]
Damit ist der mathematische MOND-Schluss bei **unveränderlicher baryonischer Masse** explizit: Eine konstante Masse erzeugt im Newtonschen Fall \(a_N\propto r^{-2}\); der angenommene Deep-MOND-Feldoperator wandelt dies in \(a\propto r^{-1}\) um, wodurch die Kreisgeschwindigkeit asymptotisch konstant wird. Zeitabhängige Uhren oder eine kosmische Expansion kommen in dieser Herleitung nicht vor.

Die Einheiten stimmen: \([GM_ba_0]=(\mathrm{m^3/s^2})(\mathrm{m/s^2})=\mathrm{m^4/s^4}\), also hat die vierte Wurzel die Einheit einer Geschwindigkeit. Mit dem Dok.-308-Wert \(a_0=1{,}033\times10^{-10}\,\mathrm{m/s^2}\) und \(M_b=3{,}5\times10^8M_\odot\) folgt \(v_\infty\approx46{,}8\,\mathrm{km/s}\), nahe den im Dok.-308-Skript verwendeten \(47\,\mathrm{km/s}\) für DDO 154. Das ist eine asymptotische Zahlenprüfung, keine vollständige Scheibenkurve.

**Statusgrenze:** Die Algebra ab der MOND-Gleichung ist **[B]**; der Zahlenwert ist eine **[K]**-Reproduktion unter den eingesetzten Parametern. Sie beweist nicht, dass die FFGFT diese Feldgleichung samt \(a_0\) vollständig aus der Torus-/Zeit-Masse-Struktur herleitet. Die aktuelle Korrektur P17 nennt die MOND-Skala teilweise hergeleitet, mit freiem Anpassungsfaktor, und die allgemeine Rotationskurve offen; R69 präzisiert die kompakte-Zeit-Verankerung von \(a_0=cH_0/(2\pi)\), während \(H_0\) kalibriert bleibt (R71). Dok. 308s Interpolationsfunktion \(\mu(x)=x/\sqrt{1+x^2}\) ist als Setzung markiert. Außerdem ist die obige Integration exakt für Kugelsymmetrie; reale Scheibengalaxien erfordern die Lösung des entsprechenden nichtkugelsymmetrischen Feldproblems und einen vollständigen Vergleich mit Rotationskurvendaten. Das Prüfskript `mond_konstante_baryonen.py` reproduziert die Grenzableitung und den Zahlenwert.

#### Einsetzen des variablen FFGFT-Massenlaufs

Die vorstehende MOND-Grenze ist eine Momentaufnahme bei festem Beobachtungszeitpunkt. Für den variablen Massenlauf sei
\[
s(\eta)=\frac{m(\eta)}{m(\eta_0)},\qquad
M_b(\eta)=s(\eta)M_{b,0}.
\]
Dok. 350 verwendet für die intrinsische FFGFT-Kopplung \(G=\xi^2/(4m)\); Dok. 384 präzisiert, dass \(m_{\rm char}G=\xi^2/4\) für beliebige Massen nur gilt, wenn \(G\) mitläuft. Nimmt man diese Relation für den galaktischen Quellsektor an, dann
\[
G(\eta)=\frac{G_0}{s(\eta)},\qquad
G(\eta)M_b(\eta)=G_0M_{b,0}.
\]
Der Newtonsche Quellparameter \(GM_b\) bleibt also invariant: Der bloße universelle Massenlauf verstärkt die galaktische Anziehung nicht. In der Deep-MOND-Grenze folgt allgemeiner
\[
v^4(\eta)=G(\eta)M_b(\eta)a_0(\eta)
=G_0M_{b,0}a_0(\eta),
\qquad
\frac{v(\eta)}{v_0}=\left(\frac{a_0(\eta)}{a_{0,0}}\right)^{1/4}.
\]
Damit hebt sich die Massenvariation von \(M_b\) gegen das Mitlaufen von \(G\) auf. Eine zeitliche Änderung der Rotationsgeschwindigkeits-Normierung käme nur noch aus einer Änderung von \(a_0\) oder aus einer nichtuniversellen Kopplung von Quelle und Testkörper.

Der Korpus verknüpft \(a_0\) in Dok. 308/R69 strukturell mit der kompakten Zeitrichtung, \(a_0=cH_0/(2\pi)\); zugleich ist \(H_0\) nach R71 eine kalibrierte kosmische Skala. Eine Regel, ob und wie \(a_0\) im galaktischen Sektor mit demselben \(s(\eta)\) läuft, ist in den geprüften Quellen nicht festgelegt. Deshalb wäre es unzulässig, entweder \(a_0\) stillschweigend konstant zu setzen oder ohne lokale Uhren-/Längenkonvention \(a_0\propto s\) als physikalische Vorhersage einzusetzen. Das Skript `mond_massenlauf_konsistenz.py` hält diese Abhängigkeit als freien Skalierungsexponenten sichtbar.

Noch eine räumliche Grenze ist unabhängig davon zu beachten: Dok. 392 zeigt, dass reine Massenvariation als konforme Skalierung Weyl-flach bleibt, während schon das äußere Feld einer isolierten Masse einen nichtverschwindenden Weyl-/Gezeitenanteil trägt. Ein homogener Zeit-Massenlauf kann daher keine lokale Galaxienbeschleunigung erzeugen. Ein räumliches Massenprofil allein in einer rein konformen Metrik schließt diese Lücke ebenfalls nicht automatisch; für die galaktische Feldgleichung braucht es den zusätzlichen lokalen Knoten-/MOND-Sektor und dessen räumliche Kopplung. Dok. 201 behauptet diesen Übergang aus dem erweiterten Lagrangian, aber P17 markiert die konkrete \(a_0\)-Normierung und die allgemeine Rotationskurve als nicht geschlossen. Der belastbare Zwischenbefund lautet daher: **Der variable Massenlauf ist mit einer invarianten baryonischen Gravitationsquelle vereinbar, sofern \(G\) invers mitläuft; MOND folgt daraus nicht.** Der MOND-Schluss folgt erst aus der zusätzlichen Niedrigbeschleunigungs-Feldgleichung, deren FFGFT-Vorwärtsherleitung und vollständige Anwendung auf reale Scheibengalaxien offen sind.
#### Radiales Profil mit endlichem Kern: möglicher Rotationsmechanismus

Die vorgeschlagene Innen-außen-Struktur ist eine andere Hypothese als der homogene Zeitlauf: Im Kern sei die relevante lokale Masse bzw. Massenskala maximal, die Uhrperiode nach \(\tilde Tm=1\) minimal, und beide Größen seien durch einen endlichen Kernradius begrenzt. Außerhalb des Kerns nehme \(m(r)\) ab und \(\tilde T(r)\) zu. Prüfen wir probeweise die zusätzliche lokale Fortsetzung der FFGFT-Relation \(Gm=\mathcal C\), also \(G(r)=\mathcal C/m(r)\), in eine Newton-artige Radialgleichung:
\[
a(r)=\frac{G(r)M_{\rm enc}(r)}{r^2},\qquad
v^2(r)=r a(r)=\frac{\mathcal C M_{\rm enc}(r)}{r m(r)}.
\]
Außerhalb des größten Teils der baryonischen Masse ist \(M_{\rm enc}(r)\simeq M\). Eine flache Kurve \(v(r)=v_f\) verlangt dann
\[
\boxed{m(r)=\frac{\mathcal C M}{v_f^2r}\propto r^{-1}},\qquad
G(r)\propto r,\qquad \tilde T(r)\propto r.
\]
Das ist ein mathematisch passender bedingter Mechanismus: Die Masse ist innen größer, die Zeitperiode innen kürzer; nach außen sinkt die Massenskala, während \(G\) und die Zeitperiode wachsen. Ein Profil wie
\[
m(r)=m_\infty+\frac{C}{\sqrt{r^2+r_c^2}}
\]
hat einen endlichen Kernwert und einen äußeren Hintergrundwert. Im Zwischenbereich \(r_c\ll r\ll C/m_\infty\) gilt näherungsweise \(m\simeq C/r\), sodass die Kurve annähernd flach ist. Bei großen \(r\) dominiert \(m_\infty\), \(G\) sättigt und die Kurve fällt wieder annähernd keplerisch.

Diese Herleitung ist ausdrücklich **[S] bedingt**, keine FFGFT-Vorhersage: Weder die punktweise Anwendung von \(Gm=\mathcal C\) noch die Profilform und ihre Skalen \(C,r_c,m_\infty\) sind für Galaxien aus den Torus-/Feldgleichungen hergeleitet. Zudem gibt es eine konkrete Konsistenzhürde. Dok. 392 enthält für die Massen-/Takt-Darstellung die Beschleunigung \(\mathbf a=-c^2\boldsymbol\nabla\ln m\). Mit dieser Gleichung würde das für den obigen flachen Lauf nötige \(m\propto1/r\) eine **nach außen** gerichtete Beschleunigung ergeben. Um mit dieser Beschleunigungsgleichung eine nach innen gerichtete flache Kreisbahnbeschleunigung \(v_f^2/r\) zu erhalten, müsste vielmehr
\[
\frac{d\ln m}{dr}=\frac{v_f^2}{c^2r},\qquad
m(r)\propto r^{v_f^2/c^2},
\]
also die Massenskala nach außen leicht **zunehmen**. Die beiden Wege \(G(r)=\mathcal C/m(r)\) in der Newton-artigen Kraftgleichung und \(\mathbf a=-c^2\boldsymbol\nabla\ln m\) sind daher nicht ohne eine gemeinsame Feldgleichung kombinierbar; sie verlangen entgegengesetzte radiale Profile. Das Skript `mond_radiales_massenprofil.py` prüft beide bedingten Ableitungen und die Vorzeichen.

#### Auflösung mit der Korpusgleichung für das Massenfeld

Die entgegengesetzten Vorzeichen entstehen, wenn man zwei verschiedene Ansätze gleichsetzt. Dok. 389 gibt selbst die nötige Unterscheidung an: \(m(r)\) ist die vom fernen Bezug aus verglichene Masse/Frequenz einer Mode; \(\rho(r)\) ist die gravitative Quellendichte. Die Korpusgleichungen lauten
\[
\mathbf a=-c^2\boldsymbol\nabla\ln m,
\qquad
\nabla^2\ln m=\frac{4\pi G}{c^2}\rho.
\]
Bei einer nach innen gerichteten Kreisbahnbeschleunigung mit flacher Geschwindigkeit \(v_f\) gilt radial \(a_r=-v_f^2/r\). Daher
\[
-c^2\frac{d\ln m}{dr}=-\frac{v_f^2}{r}
\quad\Longrightarrow\quad
m(r)=m_*\left(\frac r{r_*}\right)^\epsilon,
\qquad \epsilon=\frac{v_f^2}{c^2}>0.
\]
Das Moden-Massenmaß \(m(r)\) nimmt also nach außen minimal zu; wegen \(\tilde Tm=1\) nimmt die zugehörige Periodendauer nach außen minimal ab. **Die Quellendichte kann zugleich im Zentrum am höchsten sein:** sie ist eine andere Größe. Einsetzen des Profils in die Poisson-Gleichung ergibt
\[
\rho(r)=\frac{v_f^2}{4\pi G r^2}\qquad(r>0),
\]
also die bekannte erforderliche \(r^{-2}\)-Außendichte; die eingeschlossene Quellmasse wächst proportional zu \(r\). Das ist genau die Quellstruktur, die eine flache Kurve verlangt.

Ein endlicher Kern lässt sich ohne Singularität darstellen. Mit Kernradius \(r_c\) setze man als **rekonstruiertes Prüfprofil**
\[
\ln\frac{m(r)}{m(0)}=\frac{\epsilon}{2}\ln\left(1+\frac{r^2}{r_c^2}\right).
\]
Dann folgen direkt
\[
a_r(r)=-\frac{v_f^2r}{r^2+r_c^2},\qquad
v_c^2(r)=\frac{v_f^2r^2}{r^2+r_c^2},
\]
und
\[
\rho(r)=\frac{v_f^2}{4\pi G}\,
\frac{r^2+3r_c^2}{(r^2+r_c^2)^2},
\qquad
M_{\rm enc}(r)=\frac{v_f^2r^3}{G(r^2+r_c^2)}.
\]
Im Zentrum sind \(m\) und \(\rho\) endlich, \(\rho(0)=3v_f^2/(4\pi G r_c^2)\) ist maximal, und \(v_c\sim v_fr/r_c\). Für \(r\gg r_c\) fällt \(\rho\sim r^{-2}\), während \(v_c\to v_f\). Damit sind „dichter, langsamer Kern“ und annähernd flache Außenrotation **mathematisch miteinander vereinbar**, wenn „langsam“ die lokale Uhrperiode bezeichnet und „Dichte“ die Quelle \(\rho\), nicht das Moden-Massenmaß \(m\).

Für \(v_f=200\,\mathrm{km/s}\) ist \(\epsilon\approx4{,}45\times10^{-7}\). Über einen Radiusfaktor 100 ändert sich das Moden-Massenmaß nur um den Faktor \(100^\epsilon\approx1+2{,}05\times10^{-6}\). Eine sehr kleine Massenvariation kann also über den Gradienten eine galaktische Beschleunigung der beobachteten Größenordnung tragen.

**Was damit geklärt ist:** Es gibt keinen Vorzeichenwiderspruch zwischen hoher zentraler Quelldichte und dem aus dem Zeit-Masse-Gradienten folgenden Fall, sobald \(m\) und \(\rho\) getrennt werden. Der frühere Ansatz \(G(r)\propto1/m(r)\) war dafür unnötig und ist nicht mit der Korpus-Beschleunigungsgleichung zu vermischen.

**Was noch kein Vorwärtsbeleg ist:** Das Profil wurde aus einer gewünschten flachen Kurve rückwärts rekonstruiert. Die Korpusgleichungen zeigen die benötigte Dichteform; sie leiten noch nicht her, dass ein schwarzes Loch, die baryonischen Quellen und die FFGFT-Torus-/Knotenstruktur genau dieses \(\rho(r)\) erzeugen. Das Profil fällt außerdem nur in einem endlichen galaktischen Bereich wie \(r^{-2}\); eine äußere Abweichung beziehungsweise Abschneidung muss aus der FFGFT folgen, damit die Gesamtmasse endlich bleibt. Rechenprüfung: `mond_feldprofil_rekonstruktion.py`.

#### Vorwärtsprüfung der vorgeschlagenen Quellen A040 und Dok. 322

Die vorgeschlagene nächste Suche wurde im Korpus ausgeführt. Sie schließt die Vorwärtslücke noch nicht:

| Quelle | Tatsächlicher Inhalt | Was für \(\rho(r)\) fehlt |
|---|---|---|
| A040 | Setzt eine konforme Korrektur der Metrik an und beschreibt den RG-/Skalenlauf. A040 sagt ausdrücklich, dass die Funktion \(f\) selbst nicht bestimmt ist. R67 präzisiert außerdem den Status des Faktors 100. | Keine radiale Funktion \(f(r)\), keine Gleichung \(f\mapsto\rho(r)\), keine Randbedingungen einer Galaxie. Die A040-Setzung wählt daher nicht das Profil \(r^{-2}\) aus. |
| Dok. 322 | Gibt Fouriermoden auf \(T^4\), den \(\mathbb Z_3\)-Projektor und einen internen Massenoperator mit diskreten Eigenwerten an. | Keine Abbildung von Toruskoordinaten oder Wicklungszahlen auf den makroskopischen Radius \(r\); keine Modenbesetzungen/Koeffizienten für eine galaktische Quelle und keine resultierende dreidimensionale Dichte \(\rho(r)\). |
| Dok. 201 | Schlägt eine Amplitudengleichung und eine MOND-artige Niedrigbeschleunigungs-Gleichung vor. Die angegebene Gleichung für \(a_0\) ist nach P17 dimensions-/definitionsproblematisch; die konkrete allgemeine Rotationskurve bleibt laut P17 offen. | Kein belastbarer Vorwärtsnachweis, dass A040/Dok. 322 die Quelle oder den nötigen MOND-Übergang erzeugen. |

Damit ist DeepSeeks Vorschlag, A040 und Dok. 322 als „angehbar“ zu prüfen, umgesetzt; seine Behauptung, alle für den Vorwärtsweg nötigen Gleichungen lägen bereits vor, wird durch diese Quellen nicht gestützt. A040 liefert keine ausgewählte räumliche Funktion, und Dok. 322 besitzt in diesem Zusammenhang keine makroskopische Radialvariable. Dok. 201 ist ein zusätzlicher Ansatz, ersetzt diese fehlende Moden-zu-Quelle-Abbildung aber nicht.

**Rechenkorrektur zur Massenintegration:** Für \(\rho(r)=v_f^2/(4\pi G r^2)\) gilt
\[
M(<r)=4\pi\int_0^r \rho(r')r'^2\,dr'=\frac{v_f^2}{G}r.
\]
Die Masse wächst also **linear** mit dem äußeren Radius, nicht logarithmisch. Eine unendlich fortgesetzte \(r^{-2}\)-Quelle hat unendliche Gesamtmasse; für eine endliche Galaxie muss das Profil außerhalb des gemessenen flachen Bereichs abweichen oder abgeschnitten werden. In einer kompakten globalen Geometrie muss diese Abschließung periodisch/globally kompatibel gelöst werden; ein frei gewählter äußerer Cutoff wäre eine weitere Setzung.

#### Zusätzliche Korpusgleichung in A142: wichtiger Konsistenztest

Die erneute Suche findet eine weitere einschlägige Gleichung, die in der obigen Rückrechnung noch nicht gegengeprüft war. A142 („Gravitation Lagrange“) setzt für das Massenfeld
\[
\nabla^2m=4\pi G\rho m
\]
an und nennt dies **[B]**; zugleich beginnt das Dokument ausdrücklich mit **[SETZUNG]**. Für eine glatte vorgegebene Dichte auf dem kompakten Torus beschreibt A142 zusätzlich ein Eigenwertproblem, dessen positives Profil durch diese Dichte bestimmt wird. Das ist eine Vorwärtsgleichung für \(m\), wenn \(\rho\) schon gegeben ist; sie ist noch keine Gleichung, die \(\rho(r)\) für eine Galaxie auswählt.

**Abgrenzung der galaktischen und kosmologischen Lücke:** Die beiden offenen Punkte sind verwandt, aber nicht identisch. Galaktisch fehlt im geprüften Korpus die unabhängige Auswahl der Quelle \(\rho_*(r)\); A142 bildet eine vorgegebene Quelle auf \(m\) ab **[B, bedingt auf \(\rho\)]**, die Quelle selbst bleibt **[S]**. Kosmologisch ist ebenfalls keine unabhängige Quelldichte \(\rho_0\) festgelegt, und zusätzlich fehlt eine Projektions-/Identifikationsregel, die A142s \(\Lambda_T=-\lambda_0\) mit der beobachteten Größe \(\Lambda_{\rm obs}\) verbindet. Da A142s Ausgleichsterm im positiven Quellenfall negativ ist, während \(\Lambda_{\rm obs}\) positiv notiert wird, wäre auch die Vorzeichenabbildung zu begründen. Diese zusätzliche Brücke bleibt **[S]**; sie ist nicht bereits durch A142s Eigenwertgleichung geliefert. Die gemeinsame Aussage „in beiden Fällen fehlt nur eine Eingabe“ wäre daher zu pauschal.

Es gibt dabei eine wesentliche, bislang übersehene Abweichung zu Dok. 389. Dessen Gleichung lautet
\[
\nabla^2\ln m=\frac{4\pi G}{c^2}\rho.
\]
Die beiden Gleichungen sind nicht algebraisch identisch, denn
\[
\frac{\nabla^2m}{m}=\nabla^2\ln m+|\nabla\ln m|^2.
\]
In SI-Einheiten entspricht A142s rechte Seite \((4\pi G/c^2)\rho\) nach Division durch \(m\). Somit unterscheiden sich die Quellbeziehungen um den positiven Gradiententerm \(|\nabla\ln m|^2\). Im schwachen galaktischen Feld ist dieser Term relativ von Ordnung \(v_f^2/c^2\), also sehr klein, aber er ist nicht exakt null. A142 und Dok. 389 können für dasselbe \(m,\rho\) nicht gleichzeitig als exakte Feldgleichung gelten, sofern kein zusätzlicher Term oder eine Näherungsregel festgelegt wird.

Für die flache Zielkurve folgt aus Dok. 389 wie oben \(m\propto r^\epsilon\), \(\epsilon=v_f^2/c^2\), und \(\rho_{389}=c^2\epsilon/(4\pi G r^2)=v_f^2/(4\pi G r^2)\). Setzt man dasselbe rückwärts gewonnene Profil stattdessen in A142 ein, so ergibt sich
\[
\rho_{142}(r)=\frac{c^2}{4\pi G}\frac{\nabla^2m}{m}
=\frac{c^2\epsilon(1+\epsilon)}{4\pi G r^2}
=(1+\epsilon)\rho_{389}(r).
\]
Das Vorzeichen ist positiv und die Außenskalierung bleibt \(r^{-2}\); der relative Unterschied beträgt bei \(v_f=200\,\mathrm{km/s}\) etwa \(4{,}45\times10^{-7}\). Diese Übereinstimmung der Form ist ein neuer **bedingter algebraischer Zusammenhang [B]**, keine unabhängige Vorhersage: Das Profil \(m\propto r^\epsilon\) wurde bereits aus der gewünschten flachen Rotation rekonstruiert.

Auch das endliche Kernprofil lässt sich in beide Gleichungen einsetzen. Für
\[
m(r)=m(0)\left(1+\frac{r^2}{r_c^2}\right)^{\epsilon/2}
\]
liefert A142
\[
\rho_{142}(r)=\frac{c^2\epsilon}{4\pi G}
\frac{3r_c^2+(1+\epsilon)r^2}{(r^2+r_c^2)^2},
\]
während Dok. 389 denselben Ausdruck ohne den Zusatz \(\epsilon r^2\) im Zähler liefert. Beide Dichten sind endlich und maximal im Zentrum und gehen außen wie \(r^{-2}\). Die zuvor im Bericht angegebene endliche-Kern-Dichte gehört exakt zu Dok. 389; für A142 gilt die obige leicht abweichende Formel.

**Ergebnis der Korpusprüfung:** A142 macht den mathematischen Anschluss an eine radiale Quellendichte deutlich konkreter, als A040 oder Dok. 322 es tun. Es zeigt: Unter der aus einer flachen Kurve rückwärts erschlossenen Massenfunktion kann auch A142s Feldgleichung eine positive, endliche Kernquelle mit \(r^{-2}\)-Außenbereich tragen. Was weiterhin fehlt, ist die unabhängige Auswahl dieser Massenfunktion beziehungsweise Quelldichte aus Torus-/Knotenbesetzungen und Randbedingungen. Zusätzlich muss der Korpus klären, ob A142s \(\nabla^2m\)-Gleichung Dok. 389s \(\nabla^2\ln m\)-Gleichung ersetzen, annähern oder mit ihr durch eine gemeinsame Bewegungsgleichung verbinden soll. Skript: `mond_a142_vs_dok389.py`.

#### Klärung der Gleichungen A142 ↔ Dok. 389 und Korrektur der Potenzrechnung

Der eingefügte Text enthält bei der Potenzlösung einen Fehler. Für kugelsymmetrische Funktionen gilt \(\Delta f=f''+2f'/r\). Daher gilt bei \(m=r^\epsilon\)
\[
\Delta\ln m=\epsilon\,\Delta\ln r=\frac{\epsilon}{r^2},\qquad
|\nabla\ln m|^2=\frac{\epsilon^2}{r^2},\qquad
\frac{\Delta m}{m}=\frac{\epsilon(1+\epsilon)}{r^2}.
\]
Der im eingefügten Text angegebene Wert \(\Delta\ln m=\epsilon^2/r^2\) ist falsch; er verwechselt den Laplace-Term mit dem quadratischen Gradiententerm. Die Differenz der beiden korrekten Operatoren ist tatsächlich \(\epsilon^2/r^2\).

Mit identischer Definition der Quelldichte und nach Umrechnung auf SI-Einheiten lauten die zwei Feldansätze
\[
\text{Dok. 389: }\Delta\ln m=\frac{4\pi G}{c^2}\rho,
\qquad
\text{A142: }\frac{\Delta m}{m}=\frac{4\pi G}{c^2}\rho.
\]
Die Identität \(\Delta m/m=\Delta\ln m+|\nabla\ln m|^2\) zeigt: **Als exakte Gleichungen für dasselbe Feld und dieselbe Quelle können sie nur gemeinsam gelten, wenn \(|\nabla\ln m|^2=0\), also \(m\) räumlich konstant ist.** Für ein nichttriviales Massenprofil sind sie nicht gleichzeitig dieselbe Feldgleichung. Die Potenzrückrechnung zeigt das konkret:
\[
\rho_{389}=\frac{c^2\epsilon}{4\pi G r^2},\qquad
\rho_{142}=\frac{c^2\epsilon(1+\epsilon)}{4\pi G r^2}.
\]
Der Unterschied ist relativ klein, \(\rho_{142}/\rho_{389}=1+\epsilon\), aber die exakte Inkonsistenz verschwindet nicht durch seine Kleinheit.

Eine mögliche mathematische Abstimmung wäre, unterschiedliche Quellbegriffe festzulegen:
\[
\rho_{142}=\rho_{389}+\frac{c^2}{4\pi G}|\nabla\ln m|^2.
\]
Das wäre eine neue Identifikationsregel. Die geprüften Texte A142, Dok. 389 und Dok. 403 stellen diese Regel nicht auf. Dok. 403 Abschnitt 5 schreibt A142s Gleichung in der Variable \(q=-\ln(m/m_*)\) als \(\Delta m/m=-\Delta q+|\nabla q|^2\), behandelt aber die dort vorgegebene Dichte nicht als ausdrücklich identisch mit Dok. 389s \(\rho\). R176 prüft A142s Punktquelle, Torusausgleich und Wirkungsvariation; die Registerstelle klärt diese Gleichsetzung ebenfalls nicht.

**Damit ist Punkt 4 soweit corpusgestützt geklärt:** Der Korpus führt zwei nicht äquivalente Quellenkopplungen, benennt aber keine gemeinsame Quellendefinition und keinen Regimewechsel. Deshalb lässt sich nicht entscheiden, welche als fundamental gelten soll. Die belastbare Einordnung ist **[S] offen**; die Algebra selbst ist **[B]**. Bis die Quellenregel festgelegt ist, sind die zwei zuvor berechneten \(r^{-2}\)-Dichten getrennte bedingte Rückrechnungen, keine gegenseitige Bestätigung derselben Theoriegleichung. Die Potenz- und Kernausdrücke werden von `mond_a142_vs_dok389.py` geprüft.

**Einheitenkorrektur zur nachgereichten Gegenüberstellung:** Die Schlussfolgerung für gleiche Quelldichte bleibt bestehen, aber der im eingefügten Text gezeigte Zwischenschritt $c^2\Delta\ln m=\Delta m/m$ mischt Einheiten und ist dimensionswidrig. Mit SI-Koordinaten und einer Massendichte lauten beide Ansätze nach konsistenter Rückumrechnung
\[
\Delta\ln m=\frac{4\pi G}{c^2}\rho,\qquad
\frac{\Delta m}{m}=\frac{4\pi G}{c^2}\rho.
\]
In natürlichen Einheiten setzt man $c=1$ und die beiden rechten Seiten sind ebenfalls gleich. Gleichsetzen ergibt direkt
\[
\Delta\ln m=\frac{\Delta m}{m}
=\Delta\ln m+|\nabla\ln m|^2,
\]
also $|\nabla\ln m|^2=0$. Der Faktor $c^2-1$ darf nicht auftreten: $c^2$ ist dimensionsbehaftet und kann nicht von der dimensionslosen Zahl $1$ subtrahiert werden. Unterschiedliche Definitionen der Quelldichte könnten die Gleichungen auseinanderhalten, sind im Korpus aber nicht angegeben.

#### Gezielte Quellenprüfung der Bedeutung von \(\rho\) in A142 und Dok. 389

Die Quellensuche präzisiert die offene Voraussetzung, hebt sie aber nicht vollständig auf:

- **A142, Abschnitt „Die Feldgleichung“:** nennt ausdrücklich eine Punktmassenquelle \(\rho=m\delta^3(\mathbf r)\). In natürlichen Einheiten hat \(\rho\) die Dimension \(E^4\), also die einer Energie-/Massendichte. A142 bezeichnet sie nicht als Born-Dichte oder als Energiedichte einer Wellenfunktion.
- **Dok. 389, Abschnitt „Was sich nicht wegtransformieren lässt“:** schreibt \(\nabla^2\ln m=4\pi G\rho/c^2\) und sagt, die Spur gebe im Inneren einer Masse die Poisson-Gleichung für das Massenfeld. Eine eigene mikroskopische Definition oder eine alternative Bedeutung von \(\rho\) steht dort nicht.
- **Dok. 403, Zeichenübersicht:** vermerkt allgemein, dass \(\rho\) je nach Gleichung Energiedichte, gravitative Massendichte oder Born-Dichte bedeuten kann; für A075/A142 sollen die Symbole an der jeweiligen Gleichung erklärt werden. Für die hier verglichenen Gleichungen gibt es aber keine explizite Gegenüberstellung „\(\rho_{142}\ne\rho_{389}\)“ und keine Umrechnungs- oder Projektionsregel zwischen ihnen.

A142s Punktquellenansatz und Dok. 389s gravitative Poisson-Quelldichte sprechen somit **eher für dieselbe physikalische Massendichte** (in natürlichen Einheiten als Energie-Massendichte geschrieben; in SI massenäquivalent mit dem Faktor \(c^2\)). Der Korpus beweist diese Identität nicht ausdrücklich, nennt aber auch keinen konkreten Grund, die Quellen als verschieden zu lesen. Daher wäre es zu stark, die scheinbare Unvereinbarkeit mit einer bloß möglichen anderen \(\rho\)-Bedeutung aufzulösen.

**Folgerung für die Galaxienfrage:** Die gleiche-Quelle-Lesart ist die naheliegende Arbeitslesart. Unter ihr schließen A142 und Dok. 389 jedes nichtkonstante \(m(r)\) als gemeinsame exakte Lösung aus. Damit ist die zuvor rückwärts rekonstruierte FFGFT-Massengradienten-Erklärung flacher Rotationskurven derzeit **nicht feldgleichungskonsistent**, sofern nicht eine der beiden Gleichungen eingeschränkt/korrigiert oder eine explizite unterschiedliche Quellendefinition ergänzt wird. Das ist stärker als „Vorwärtsprofil noch nicht hergeleitet“: Es gibt zusätzlich eine interne Konsistenzhürde. Status: Gleichungskonsequenz **[B] unter gemeinsamer Quelle**; die Wortlaute legen diese Lesart nahe, doch eine explizite Korpusidentität fehlt **[S]**; Auflösung des Konflikts **[S]**. Keine offiziellen Korpusdateien wurden geändert.


#### Vergleich bei gemeinsamer glatter Quelle und identischen Zentralbedingungen

Zur konkreten Prüfung wurden die beiden radialen Gleichungen nicht mehr für dasselbe vorgegebene \(m(r)\), sondern als getrennte Vorwärts-ODEs mit derselben Quelle gelöst. Verwendet wurde das glatte Kernprofil
\[
\rho(r)=\frac{v_f^2}{4\pi G}\frac{r^2+3r_c^2}{(r^2+r_c^2)^2},
\]
das zuvor aus der Dok.-389-Massenfunktion rückwärts gewonnen wurde. Beide ODEs erhielten dieselben regulären Zentralbedingungen \(m(0)=m_0\), \(m'(0)=0\). Im lokalen Kugelraum wurde kein Torus-Ausgleichsterm verwendet.

Mit \(x=r/r_c\), \(\epsilon=v_f^2/c^2\) und \(q=\ln(m/m_0)\) ist die Dok.-389-Gleichung
\[
q''+\frac2xq'=\epsilon\frac{x^2+3}{(x^2+1)^2},
\qquad q(0)=q'(0)=0,
\]
mit exakter Lösung \(q_{389}=\tfrac\epsilon2\ln(1+x^2)\). A142 verlangt stattdessen für \(u=m/m_0\)
\[
u''+\frac2xu'=\epsilon\frac{x^2+3}{(x^2+1)^2}u,
\qquad u(0)=1,\quad u'(0)=0.
\]
Die zweite Gleichung wurde numerisch integriert. Die Profile unterscheiden sich, wie die Identität verlangt, doch beide sind variabel. Die aus \(a_r=-c^2q'(r)\) abgeleiteten Kreisgeschwindigkeiten sind nahezu gleich:

| \(r/r_c\) | \(v_{389}\) [km/s] | \(v_{142}\) [km/s] | relative Differenz in \(v^2\) |
|---:|---:|---:|---:|
| 1 | 141,421356 | 141,421352 | \(-6{,}4\times10^{-8}\) |
| 5 | 196,116135 | 196,116108 | \(-2{,}8\times10^{-7}\) |
| 10 | 199,007438 | 199,007403 | \(-3{,}5\times10^{-7}\) |
| 100 | 199,990001 | 199,989957 | \(-4{,}35\times10^{-7}\) |

**Präzisierung des vorigen Schlusses:** Bei gleicher Quelle können A142 und Dok. 389 nicht dasselbe nichtkonstante \(m(r)\) exakt erfüllen. Daraus folgt aber nicht, dass die getrennt gelösten Gleichungen nur konstantes \(m\) zulassen. Mit derselben Quelle liefern sie zwei verschiedene, nahe beieinanderliegende variable Profile; in diesem bedingten Beispiel sagen beide nahezu dieselbe flache Rotationskurve voraus.

**Reichweite:** Das ist kein unabhängiger Nachweis, dass FFGFT Galaxienrotationen erklärt. Die Quelle \(\rho(r)\) wurde aus der Zielkurve rückwärts gewählt und fällt unbegrenzt wie \(r^{-2}\), sodass ihre Gesamtmasse ohne äußeren Übergang divergiert. Außerdem lässt die lokale Rechnung den auf dem kompakten Torus erforderlichen \(\Lambda_T\)-Ausgleich weg. Offen bleiben daher die Vorwärtsauswahl der Quelle, ihr äußerer Abschluss und die konsistente Einbettung in die Torusgleichung. Skript: `mond_gemeinsame_quelle_ode.py`.

#### Wirkung des Torus-Ausgleichsterms \(\Lambda_T\)

A142s kompakte Gleichung lautet in natürlichen Einheiten
\[
\Delta m=(4\pi G\rho+\Lambda_T)m,
\qquad \Lambda_T=-\lambda_0,
\]
mit \(\lambda_0\) als unterstem Eigenwert von \(-\Delta+4\pi G\rho\). In SI-Einheiten mit einer Massendichte ist dieselbe Gleichung
\[
\frac{\Delta m}{m}=\frac{4\pi G}{c^2}\rho+\Lambda_T,
\]
Hier ist \(\lambda_0\) der unterste Eigenwert des SI-Operators \(-\Delta+(4\pi G/c^2)\rho\).
Für \(q=\ln(m/m_*)\) lautet sie in SI
\[
\Delta q+|\nabla q|^2=\frac{4\pi G}{c^2}\rho-\lambda_0.
\]
Der Ausgleich ist also nicht einfach ein frei einstellbarer Galaxien-Cutoff: Er wird durch die gesamte Quelldichte und den Torusoperator bestimmt.

Im äußeren Bereich des rückgerechneten Profils gilt \(4\pi G\rho/c^2\simeq\epsilon/r^2\), mit \(\epsilon=v_f^2/c^2\). Der relative Einfluss des konstanten Terms ist daher
\[
\frac{\lambda_0}{4\pi G\rho/c^2}\simeq\frac{\lambda_0 r^2}{\epsilon},
\qquad r_\Lambda:=\sqrt{\frac{\epsilon}{\lambda_0}}.
\]
Für \(r\ll r_\Lambda\) ist der Ausgleich gegenüber dem lokalen \(r^{-2}\)-Quellterm klein; bei \(r\sim r_\Lambda\) wird er wesentlich. Da \(\lambda_0\) vom ganzen Torus und der vollständigen Dichte abhängt, kann \(r_\Lambda\) ohne Torusgröße und globale \(\rho\)-Verteilung nicht numerisch bestimmt werden. Der Term ändert somit nicht automatisch die lokal rekonstruierte flache Kurve, kann aber den globalen Außenübergang beeinflussen. Er liefert für sich allein noch keinen konkreten endlichen Cutoff.

Für Dok. 389 gibt der Korpus keine entsprechende Torus-Ergänzung an. Fügt man probeweise eine Konstante \(\Lambda_{389}\) hinzu, erzwingt die Integration über den Torus \(\Lambda_{389}=-(4\pi G/c^2)\langle\rho\rangle\). Wenn dasselbe nichtkonstante \(q\) zugleich die beiden kompensierten Gleichungen erfüllte, ergäbe Subtraktion
\[
|\nabla q|^2=\Lambda_T-\Lambda_{389}=\mathrm{const}.
\]
Auf einem glatten kompakten Torus hat \(q\) ein Maximum und Minimum, wo \(\nabla q=0\); daher müsste diese Konstante null sein und \(q\) überall konstant. Ein bloßer konstanter Ausgleichsterm beseitigt die exakte gemeinsame-Profil-Inkonsistenz also nicht. Das Resultat ist **[B] bedingt** auf dieselbe Quelle und eine konstante Kompensation in beiden Gleichungen; die Erweiterung von Dok. 389 um \(\Lambda_{389}\) ist selbst nur ein Prüfansatz.

**Was der \(\Lambda_T\)-Schritt zur Leitfrage beiträgt:** Er ist für die globale Toruslösung unverzichtbar und könnte den Außenbereich der Galaxienquelle verändern. Er kann die fehlende Vorwärtsauswahl von \(\rho(r)\) nicht ersetzen und hebt die Nichtidentität der beiden lokalen Feldgleichungen nicht auf. Die lokale Rechnung ohne \(\Lambda_T\) bleibt daher ein brauchbarer innerer Grenzfall, nicht die globale FFGFT-Galaxienlösung. Status: Eigenwert-Ausgleich aus A142 **[B]**; konkreter Übergangsradius und Quelle aus Torusdynamik **[S]**.


#### Abgleich: galaktische Quelle, Torus-Ausgleich und kosmologische Projektion

Die Quell- und Projektionsgleichungen aus A142, A090, Dok. 313, Dok. 392 und Dok. 404 wurden nebeneinandergestellt. Der Korpus verbindet sie derzeit nicht zu einem einzigen „fehlende Masse“-Term:

| Sektor | Größe/Gleichung | Was sie beschreibt | Korpusstatus der Verbindung |
|---|---|---|---|
| Lokales statisches Massenfeld | A142: \(\Delta m=(4\pi G\rho+\Lambda_T)m\); auf dem Torus \(\Lambda_T=-\lambda_0\) | Eigenwertausgleich für eine **vorgegebene räumliche Quelle** \(\rho(\mathbf x)\). \(\Lambda_T\) ist durch deren gesamtes Profil und den Träger festgelegt. | Keine Herleitung von galaktischem \(\rho(r)\) aus den Torusmoden; kein Verweis auf \(\Omega_m\) oder \(\Lambda_{\rm obs}\). |
| Galaktische Rotationskurven | Dok. 313, Abschnitt „Dunkle Materie: zwei Regime“; Dok. 308 | FFGFT benötigt dort nach der Korpusdarstellung keine Teilchen-Dunkle-Materie; die Übergangsskala \(a_0\) trägt den galaktischen Ansatz. Die vorliegende \(r^{-2}\)-Dichte ist dagegen eine Rückrechnung aus einer Zielkurve. | Der konkrete Übergang von Torus-/Massenfeldgleichung zu \(a_0\) und einer Galaxienquelle ist nicht durch diese Prüfung geschlossen. |
| Kosmische Materiebuchführung | Dok. 313: \(\Omega_m^*=0{,}325\) aus Halbzyklusbedingung unter geerbter FLRW-Form \(E(z)\) | In der FLRW-Übersetzung enthält \(\Omega_m^*\) Baryonen plus den CDM-Anteil. Was diesen Anteil in der kompakten Lesart trägt – wirkliche Materie oder ein Profil \(m(\theta)\) – wird ausdrücklich offengelassen. | Dok. 313 erklärt diese offene Hintergrundfrage ausdrücklich **unabhängig von der galaktischen Frage**. |
| Beschleunigung/Dunkle Energie | Dok. 404: \(\Lambda_{\rm obs}\), \(\Lambda^*=1/R_H^2\), \(\kappa=\Lambda_{\rm obs}R_H^2\simeq2{,}10\) | Beobachtete Beschleunigungsgröße und ihre Deutung als ausgerollte Erscheinung der Zyklus-Abschlussskala. | Keine Ableitung aus A142s \(\Lambda_T\); gleicher griechischer Buchstabe bedeutet hier keine gleiche Größe. |
| Allgemeine Dimensionsprojektion | A090: \(T^4\to\mathbb R^3\times\mathbb R_t\) und verlustbehaftete Raumprojektionen | Beschreibt die Träger-/Informationsprojektion, aber keine Abbildung einer Quellendichte auf \(\rho(r)\), \(m(\theta)\) oder \(\Omega_m\). | Die benötigte Quelle-zu-Projektion-Regel ist dort nicht angegeben. |

**Vorzeichen und Rolle:** Für eine positive Quelle ist A142s Eigenwert \(\lambda_0>0\), also \(\Lambda_T=-\lambda_0<0\) in der linken Feldgleichung. Dok. 404s beobachtetes \(\Lambda_{\rm obs}>0\) steht für Beschleunigung. Die positive Zahl \(\lambda_0\) könnte formal eine Skala mit Dimension \(L^{-2}\) liefern; sie ist aber ein Quelloperator-Eigenwert, während \(\Lambda_{\rm obs}\) aus kosmologischen Lichtweg-/Beschleunigungsdaten stammt. Eine Identifikation erfordert eine neue Projektions- und Vorzeichenregel, die im Korpus nicht steht.

**Antwort auf die Frage nach „derselben fehlenden Masse“:** Als gemeinsame FFGFT-Ursache ist das eine prüfbare Hypothese, aber die vorhandenen Rechnungen belegen sie nicht. Der Korpus führt momentan drei verschiedene Dinge: (i) eine lokale gravitative Quelle \(\rho(\mathbf x)\), (ii) den torusweiten Ausgleich \(\Lambda_T\), (iii) kosmologische Dichteanteile bzw. die Zyklusskala nach Projektion. Dok. 313 trennt sogar ausdrücklich die offene kosmologische CDM-Buchführung von der galaktischen Rotationskurvenfrage. Deshalb dürfen wir diese Beiträge aktuell nicht als denselben fehlenden Masseanteil verbuchen.

Die konkrete gemeinsame Herleitung, die nötig wäre, ist ein Quell-/Projektionsoperator, der aus einer einzigen torusdefinierten Verteilung sowohl das lokale Feld \(m(\mathbf x)\) und die galaktische Übergangsskala als auch den projizierten Hintergrund \(m(\theta),\Omega_m,\Lambda_{\rm obs}\) erzeugt und dabei den A142-Eigenwertausgleich konsistent mitführt. Das ist eine klar formulierte Forschungsaufgabe, aber noch keine aus dem vorhandenen Korpus ableitbare Formel **[S]**. Geprüfte Stellen: A090; A142; Dok. 313 Abschnitt 1025ff.; Dok. 392; Dok. 404 Abschnitte „Was keine Lesart ändert“ und „Die eingerollte Lesart“.

#### Nachtrag zur gemeinsamen Projektionsregel: A142 enthält eine kosmische Abschirmspur

Die Quersuche ergibt eine Präzisierung der früheren Tabelle: A142 verbindet seinen homogenen Hintergrund ausdrücklich mit einem **kosmischen Abschirmeffekt**. Dort steht \(\Lambda_T=-4\pi G\rho_0\) und daneben die Behauptung \(\xi_{\rm eff}=\xi/2\). R176 nimmt jedoch ausdrücklich zurück, dass die Halbierung von \(\xi\) aus der Auslöschung des homogenen Terms allein folgt. Auf dem Torus wird \(\Lambda_T=-\lambda_0\) aus der vorgegebenen Quelle bestimmt. A142 enthält damit eine kosmologische Abschirmidee; es enthält aber noch keine Herleitung von Dok. 404s beobachtetem \(\Lambda_{\rm obs}\), \(\kappa\) oder der projizierten \(\Omega_m\).

Es gibt einen interessanten, **bedingten** Skalenzusammenhang. Identifiziert man A142s homogene SI-Quelldichte \(\rho_0\) mit der standardkosmologischen massenäquivalenten Dichte
\[
\rho_{\Lambda,\rm eq}=\frac{\Lambda_{\rm obs}c^2}{8\pi G},
\]
dann folgt allein algebraisch aus A142s \(\Lambda_T=-4\pi G\rho_0/c^2\):
\[
\Lambda_T=-\frac12\Lambda_{\rm obs},\qquad
\frac{|\Lambda_T|}{\Lambda^*}=\frac{\kappa}{2},\qquad \Lambda^*=R_H^{-2}.
\]
Mit Dok. 404s DESI-Wert \(\kappa=2{,}10\pm0{,}05\) ergibt sich \(|\Lambda_T|/\Lambda^*=1{,}050\pm0{,}025\); die Halbzykluswerte \(\kappa^*=2{,}03\) und \(2{,}06\) ergäben entsprechend \(1{,}015\) und \(1{,}030\). Das ist eine nahe Größenordnung zur Abschlussskala, aber keine unabhängige Vorhersage: Die Identifikation \(\rho_0=\rho_{\Lambda,\rm eq}\) importiert bereits die FLRW-/Einstein-Zuordnung und ist im FFGFT-Korpus nicht hergeleitet. Zudem bleibt \(\Lambda_T\) als Ausgleich im Feldoperator negativ, während \(\Lambda_{\rm obs}\) als Beschleunigungsgröße positiv ist. Die Betragsnähe behebt weder den Vorzeichenunterschied noch liefert sie die fehlende Projektionsregel. Rechenweg: `mond_lambda_crosslink.py`.

**Präzisierung des Schlusses:** Es wäre zu stark zu sagen, der Korpus enthalte keinerlei kosmische Spur zwischen Torusausgleich und Kosmologie: A142 nennt ausdrücklich kosmische Abschirmung. Korrekt ist: A142s Abschirmterm und Dok. 404s kosmologische Abschlussskala stehen in einer plausiblen, dimensionsmäßig passenden Beziehung, aber die konkrete Dichteidentifikation und Projektion fehlen; R176 verwirft die naheliegende Ableitung von \(\xi/2\) durch bloße Auslöschung. Das eröffnet eine gezielte Forschungsfrage **[S]**, noch keinen geschlossenen Zusammenhang **[B]**.

Diese Spur verbindet noch nicht die **galaktische** Quelle mit dem kosmologischen Term. Dok. 313 erklärt die galaktische \(a_0\)-Frage ausdrücklich unabhängig von der kosmologischen CDM-Buchführung. Außerdem ist die frühere Galaxien-Rückrechnung nur dann „intern konsistent“, wenn A142 und Dok. 389 als alternative ODEs getrennt gelöst werden; ein einziges Feldprofil, das beide Gleichungen mit derselben Quelle zugleich erfüllt, existiert außer dem konstanten Sonderfall nicht.

#### Statuskorrektur und Abschluss der Suche nach einer Projektionsregel

Der erneute gezielte Korpusabgleich bestätigt: A142 enthält eine **kosmische Abschirmidee** über den homogenen Hintergrund \(\rho_0\) und \(\Lambda_T\); R176 markiert aber nur die konkrete Folgerung \(\xi_{\rm eff}=\xi/2\) aus bloßer Auslöschung als **[S] nicht hergeleitet**, nicht als **[X] widerlegt**. Das ist eine Statuskorrektur gegenüber der nachgereichten Zusammenfassung.

Die Suche nach einer Formel, die A142s \(\rho_0\) bzw. \(\Lambda_T\) auf Dok. 404s \(\Lambda_{\rm obs}\), \(\Lambda^*\) oder \(\kappa\) abbildet, umfasste A090, A142, Dok. 312/313/392/404 sowie R176 und die zugehörigen Forschungsbeitragsstellen. Gefunden wurde die bedingte Dichteidentifikation aus dem vorigen Abschnitt, aber keine unabhängige Projektionsgleichung. Dok. 313 benennt den Träger des kosmologischen CDM-Buchführungsterms ausdrücklich offen und getrennt von der galaktischen \(a_0\)-Frage; A090 gibt eine allgemeine dimensions-/repräsentationsbezogene Projektionskette, jedoch keine Abbildung \(\rho_0\mapsto\Lambda_{\rm obs}\).

**Auch die Statusformulierung „A142 und Dok. 389 gelten alternativ“ ist keine Korpusaussage.** Die Rechnung hat beide ODEs getrennt als Kandidaten gelöst. Algebraisch können sie mit gleicher Quelle und demselben nichtkonstanten Feld nicht zugleich gelten. Ob der Korpus sie als Regime-Alternativen versteht, ist nicht angegeben; daher bleibt die gemeinsame Feldgleichung eine offene Konsistenzfrage **[S]**, nicht bereits eine geklärte alternative Modellwahl. Ebenso ist „intern konsistent“ nur im eingeschränkten Sinn korrekt: Jede getrennte Rückrechnung ist für sich konsistent mit ihrer angesetzten Gleichung; der gemeinsame Korpusanspruch ist damit nicht konsistent gemacht.

Damit ist die gezielte Suchrunde abgeschlossen: Es gibt eine kosmische Abschirmspur und eine numerisch nahe, aber zirkulär bedingte Skalenbeziehung; eine native Projektionsregel \(\rho_0\to\Lambda_{\rm obs}\) und eine explizite Verbindung zu galaktischer \(a_0\) wurden nicht gefunden. Die bedingte Rechnung bleibt **[B] algebraisch**, ihre Dichteidentifikation und physikalische Deutung **[S]**.

#### Letzte Statusnuance zur nachgereichten Zusammenfassung

„Die numerische Nähe ist unabhängig von der Dichteidentifikation“ ist nicht widerlegt, sondern ohne unabhängige Herleitung **nicht belegt**; für diese Aussage ist **[S]** angemessen, nicht **[X]**. **[X]** passt nur zur eng textbezogenen Behauptung „Der Korpus erklärt A142 und Dok. 389 ausdrücklich zu Alternativmodellen“: In den geprüften Dokumenten steht diese explizite Festlegung nicht. Das widerlegt nicht die Möglichkeit, sie für eine Vergleichsrechnung getrennt zu behandeln; es widerlegt nur, dass der Korpus sie ausdrücklich so klassifiziert.

#### Statusdarstellung und Reihenfolge der nächsten Prüfung

Die vorgeschlagene Zwischenmarke **[S−]** wird nicht eingeführt: Der Forschungsauftrag verlangt ausschließlich die bestehenden offiziellen FFGFT-Statusmarker. Teilweise belegte, aber nicht geschlossene Aussagen bleiben mit **[S]** gekennzeichnet und erhalten eine Klartextqualifikation (zum Beispiel: „A142 nennt kosmische Abschirmung; die Abbildung auf \(\Lambda_{\rm obs}\) fehlt“). **[X]** gilt nur für die präzise geprüfte Aussage und den geprüften Korpusumfang; es wird nicht aus bloß fehlender Herleitung abgeleitet.

**Priorität für den nächsten Schritt: kosmologische Brücke \(\rho_0\to\Lambda_{\rm obs}\).** Sie ist vorläufig enger prüfbar als eine gemeinsame galaxien-kosmologische Regel: A142 liefert \(\Lambda_T=-4\pi G\rho_0\) als homogenen Ausgleich und Dok. 404 liefert \(\Lambda_{\rm obs}=\kappa/R_H^2\). Zuerst muss untersucht werden, ob A142s eigene Torus-/Hintergrunddaten \(\rho_0\) oder \(\lambda_0\) ohne Einsetzen der standardkosmologischen \(\rho_{\Lambda,\rm eq}\) bestimmen. Erst danach kann die bedingte Faktor-\(1/2\)-Nähe als unabhängige Vorhersage geprüft werden. Der galaktische Vorwärtsweg \(\rho(r)\) bleibt eine getrennte zweite Prüfung; eine gemeinsame Regel für beide Sektoren ist erst sinnvoll, wenn diese Quellenbegriffe jeweils festliegen.

#### Ergebnis der Prüfung: Welche Größen bestimmt der Korpus tatsächlich?

Geprüft wurden A142, A040, A090, Dok. 312, 313, 322 und 404 sowie R176, jeweils in den deutschen Korpusfassungen. Die folgenden Aussagen beziehen sich auf diesen ausdrücklich genannten Prüfumfang.

**Torusdaten und Geometrieskala.** A090 und Dok. 322 geben eine kompakte \(T^4\)-Geometrie, Fouriermoden und spektrale Strukturen an. Dok. 322 schreibt für einen Torus mit Radius \(R\) das Laplace-Spektrum \(|n|^2/R^2\) hin. Dok. 312 verankert die kosmologische Abschlussskala über \(R_H=c/H_0=(2/\pi)\bar\lambda_e/\xi^{10}\) und \(\Lambda^*=R_H^{-2}\); Dok. 404 definiert \(\Lambda_{\rm obs}=\kappa/R_H^2\), wobei \(\kappa\) aus dem dort angegebenen kosmologischen Datenvergleich stammt. Diese Geometrie- und Projektionsskalen liefern jedoch **keine Gleichung für A142s Hintergrundquellendichte \(\rho_0\)**.

**\(\rho_0\) getrennt von \(\lambda_0\).** A142 setzt im homogenen Fall \(\Lambda_T=-4\pi G\rho_0\). Für eine vorgegebene inhomogene Dichte formuliert A142 stattdessen das Eigenwertproblem \((-\nabla^2+4\pi G\rho) m=\lambda_0m\) und setzt \(\Lambda_T=-\lambda_0\). Damit ist \(\lambda_0\) bei vollständig vorgegebenem Operator eine mathematisch bestimmte Spektralgröße; sie ist aber **nicht allein durch die Torusgeometrie bestimmt**, denn der Operator enthält gerade das Dichteprofil \(\rho\). A142 nennt Grenzen in Abhängigkeit von \(\min\rho\) und \(\langle\rho\rangle\), bestimmt diese Dichtewerte jedoch nicht aus \(\xi\), den Teilchenmoden oder einer angegebenen Toruslänge. Die Modeetiketten in Dok. 322 werden nicht auf eine kosmologische Quelldichte abgebildet. A040 setzt eine beschränkte Torusfunktion \(f\) in der konformen Metrikkorrektur an; dort wird kein konkretes \(f\)-Profil angegeben, aus dem \(\rho_0\) folgte.

**Vorzeichen.** Innerhalb von A142 ist das Vorzeichen von \(\Lambda_T\) keine freie Wahl, sobald eine positive Dichte bzw. der positive niedrigste Eigenwert vorausgesetzt wird: aus der dortigen Gleichung folgt \(\Lambda_T=-4\pi G\rho_0<0\) im homogenen positiven Fall und \(\Lambda_T=-\lambda_0<0\) im entsprechenden positiven Eigenwertproblem. Dok. 404 führt \(\Lambda_{\rm obs}>0\) als beobachtete kosmologische Beschleunigungsgröße. Daher kann die frühere Faktor-nähe nur eine **Betragsbeziehung** sein; sie ist keine Gleichheit der vorzeichenbehafteten Größen. Der Korpusabschnitt liefert keine Projektionsregel, die diesen Vorzeichenwechsel physikalisch erklärt.

**Vorgegebene Ausgänge A/B/C.** Ergebnis **C** für die zentrale Frage: Der geprüfte Korpus bestimmt weder \(\rho_0\) noch einen numerischen \(\lambda_0\) unabhängig aus den genannten Torusdaten. Genauer: \(\lambda_0\) ist als Eigenwert *bedingt berechenbar*, wenn \(\rho(x)\), Geometrie und Randbedingungen bereits vorliegen; die für eine unabhängige Vorhersage erforderlichen Eingaben sind hier nicht gemeinsam festgelegt. Die bedingte Identifikation \(\rho_0=\rho_{\Lambda,\rm eq}\) importiert daher weiterhin eine externe kosmologische Zuordnung. Folglich bleibt \(|\Lambda_T|/\Lambda^*=\kappa/2\) eine algebraisch korrekte **[B] unter dieser Identifikation**, aber eine unabhängige FFGFT-Vorhersage ist **[S]**. Auch der Bezug zwischen A142s negativem Ausgleichsterm und Dok. 404s positivem \(\Lambda_{\rm obs}\) bleibt **[S]**. Im geprüften Umfang ist die fehlende Dichte-/Projektionsabbildung nicht widerlegt (**[X]** wäre hierfür unpassend), sondern nicht geliefert.

Die Suche nach einem numerischen Ableitungsweg aus den gegebenen Moden ist damit abgeschlossen, nicht weil Torus-Spektralrechnung unmöglich wäre, sondern weil die Spektralaufgabe keine festgelegte Dichtefunktion als Potential erhält. Der konkrete fehlende Input ist ein FFGFT-eigener Operator bzw. eine Quellgleichung, die \(\rho(x)\) aus Geometrie und Moden bestimmt, zusammen mit einer Regel, die dessen \(\lambda_0\) auf die positive beobachtete Projektionsgröße \(\Lambda_{\rm obs}\) abbildet.

#### Nächste Spur: galaktische Rotation und kosmologische Massenbuchführung

Der gezielte Abgleich von A142, A040, Dok. 308, 313 und 322 präzisiert die offene galaktische Frage: **Die FFGFT behandelt die galaktische „fehlende Masse“ nicht einfach als eine noch abzuleitende Halo-Dichte \(\rho(r)\).** Dok. 308 setzt eine geänderte Trägheitsrelation an,
\[
a=\sqrt{a_N^2+a_Na_0},\qquad a_0=\frac{c^2\xi^{10}}{4\bar\lambda_e},
\]
und erhält im äußeren Regime \(v^4=GM_ba_0\). Der Korpus nennt dafür einen erfolgreichen Vergleich für die gasdominierte Zwerggalaxie DDO 154, weist aber für die dort aufgeführten Spiralgalaxien Abweichungen von etwa 18–19 % aus; der Bullet-Cluster-Fall bleibt offen. Das ist eine **Vorwärtsrelation für die Beschleunigung bei gegebener baryonischer Quelle**, keine Herleitung einer effektiven räumlichen Massendichte aus Torusmoden.

A142 enthält zusätzlich das Kandidatenpotential \(v^2(r)=GM/r+\kappa r^2\), aber im geprüften Abschnitt weder eine Auswahlregel für \(\kappa\) aus Torusdaten noch eine Ableitung eines universellen \(\rho(r)\)-Profils. A040s beschränkte Funktion \(f\) ist ebenfalls nicht konkret bestimmt. Dok. 322 liefert Teilchenmoden, aber kein Mapping dieser Moden auf galaktische Radiusprofile. Deshalb wäre die Frage „welche Halo-Dichte erzeugt die FFGFT?“ für Dok. 308 nicht die passende Wiedergabe der vorhandenen FFGFT-Ansatzwahl: Dort wird der Rotationseffekt als Trägheitsregime beschrieben.

Die **kosmologische** Frage bleibt davon unterschieden. Dok. 313 sagt ausdrücklich, dass bei der kosmologischen \(z\to\chi\)-Übersetzung der CDM-Buchführungsterm noch einen Träger braucht: tatsächliche Materie oder eine Eigenschaft des Massenlauf-Profils \(m(\theta)\). Es gibt im geprüften Korpus keine Gleichung, die diese kosmologische Buchführung aus Dok. 313 mit Dok. 308s galaktischer \(a_0\)-Relation herleitet. Die frühere Frage nach einer „gemeinsamen fehlenden Masse“ zerfällt daher in zwei präzise Fragen: (i) ob das galaktische Trägheitsgesetz aus einer zugrunde liegenden FFGFT-Dynamik folgt und über den bereits dokumentierten DDO-154-Test hinaus trägt; (ii) wodurch der kosmologische CDM-Buchführungsterm im statischen Massenlauf tatsächlich getragen wird. Eine gemeinsame Projektionsregel, die beide Antworten aus derselben Quelle liefert, bleibt **[S]**.

**Statussprache:** Die nachgereichte Zusammenfassung setzt **[X]** teilweise mit „im geprüften Umfang nicht gefunden“ gleich. Das widerspricht der zuvor festgehaltenen offiziellen Verwendung, in der **[X]** eine widerlegte bzw. fehlgeschlagene Behauptung und nicht bloß eine nicht aufgefundene Herleitung bezeichnet. Daher bleiben „keine unabhängige Bestimmung gefunden“ und „gemeinsame Abbildung fehlt“ **[S]**, mit Angabe des geprüften Umfangs. **[X]** ist hier nur dann angebracht, wenn eine konkrete behauptete Gleichung oder numerische Vorhersage im geprüften Test tatsächlich scheitert. Ebenso wird die Betragsnähe \(|\Lambda_T|/\Lambda^*=\kappa/2\) als **bedingte numerische Koinzidenz [B]** geführt, nicht als positiver Hinweis auf eine physikalische Verbindung.

#### Korpusnachtrag: ältere gemeinsame Ansätze und die Bedeutung von \(\rho_0\)

Eine erweiterte Suche in den historischen und narrativen Dokumenten 068, 140, 201 und 205 präzisiert zwei frühere Aussagen dieses Berichts. Sie werden hiermit eingeschränkt: **Der Korpus enthält ältere gemeinsame Ansätze und eine torusbezogene Setzung für eine Vakuumamplitude.** Sie liefern aber nicht ohne Weiteres die fehlende aktuelle Ableitung von A142s Massendichtequelle auf Dok. 404s \(\Lambda_{\rm obs}\).

**Dok. 140/201: \(\rho_0=1/\xi^2\).** Diese Dokumente setzen bzw. behaupten für das komplexe Vakuumfeld einen homogenen Grundzustand mit \(\rho_0=1/\xi^2\). Das ist ein corpus-eigener Kandidat für eine aus \(\xi\) bestimmte **dimensionslose Vakuumamplitude**. Es ist nicht automatisch A142s \(\rho_0\): Dort steht \(\rho_0\) als Quelle in \(\nabla^2m=4\pi G\rho_0m+\Lambda_Tm\), und die Dimensionsbilanz der Feldgleichung verlangt in natürlichen Einheiten für diese Quelldichte \([\rho_0]=E^4\) (\([m]=E\), \([G]=E^{-2}\)). Dok. 201 wechselt zwischen „Amplitude“, „Dichte“ und „Energiedichte“ und schreibt zugleich \(\rho_0=1/\xi^2\) ohne dimensionsbehaftete Brücke. Damit ist eine Identifikation dieser beiden \(\rho_0\)-Größen im geprüften Korpus nicht dimensionsklar hergeleitet. Außerdem schreibt Dok. 201 selbst, dass die effektive Dunkle-Energie-Skala über das gemessene \(H_0\) kalibriert ist; seine Gleichungen geben daher keine unabhängige numerische Vorhersage für A142s \(\lambda_0\) oder Dok. 404s \(\Lambda_{\rm obs}\). Die korrekte Aussage ist folglich nicht „im Korpus gibt es gar keine torusbasierte \(\rho_0\)-Setzung“, sondern: **Es gibt eine Setzung/Behauptung für die normierte Vakuumamplitude; die erforderliche Abbildung auf A142s physikalische Quelldichte fehlt [S].**

**Dok. 068: gemeinsame lineare Potentialform.** Dok. 068 schlägt \(\Phi(r)=-Gm/r+\kappa r\) ausdrücklich als gemeinsame Erklärung galaktischer Rotationskurven und kosmischer Beschleunigung vor. Derselbe Abschnitt hält jedoch fest, dass der lineare Term aus dem dortigen Zeitfeldansatz nicht folgt und eine zusätzliche Setzung ist; die gemeinsame Deutung bleibt **[S]**. Das widerlegt die Aussage „es gibt überhaupt keinen gemeinsamen Ansatz“. Es belegt aber keine aus Torusdaten abgeleitete oder numerisch geprüfte gemeinsame Projektionsregel. Zudem ist diese Potentialform nicht identisch mit Dok. 308s späterem Trägheitsgesetz \(a=\sqrt{a_N^2+a_Na_0}\); der Korpus liefert keine Abbildung, die beide Ansätze gleichsetzt.

**Dok. 205 und die aktuelle Trennung.** Dok. 205 verbindet die galaktische Übergangsskala \(a_0\) mit \(\xi\) und die kosmologische Abschlussskala \(\Lambda^*=R_H^{-2}\) mit der über \(H_0\) kalibrierten Skalenkette. Das zeigt eine gemeinsame Parameter- und Geometriesprache, aber keine gemeinsame dynamische Quelle: die beiden Größen folgen dort über unterschiedliche Relationen. Die jüngeren Dokumente 308, 312, 313 und 404 schärfen genau diese Unterscheidung; Dok. 313 lässt den kosmologischen Träger des CDM-Buchführungsterms offen und trennt ihn von der galaktischen \(a_0\)-Frage.

**Korrigierte Gesamtaussage.** Drei Aussagen sind nun auseinanderzuhalten: (i) Ein älterer gemeinsamer Vorschlag existiert in Dok. 068 **[S]**, ist dort aber ausdrücklich nicht aus dem Zeitfeld hergeleitet. (ii) Die kosmologische Vakuumamplitude \(1/\xi^2\) ist in Dok. 140/201 angegeben, doch ihre Gleichsetzung mit A142s Quelldichte ist dimensionsmäßig nicht geschlossen und der Energiewert wird an \(H_0\) kalibriert **[S]**. (iii) Eine aktuelle, dimensionskonsistente und unabhängig numerisch prüfbare gemeinsame Regel für A142/404 und Dok. 308/313 ist im gezielt geprüften Korpusumfang weiterhin nicht gefunden **[S]**. Daher war die frühere Formulierung, die Quellen bestimmten „weder \(\rho_0\) noch einen numerischen \(\lambda_0\)“ ohne diese Begriffsqualifikation zu pauschal. Die Faktor-1/2-Nähe bleibt trotzdem bedingt: Keine der neu gefundenen Stellen leitet A142s dimensionsbehaftete Quelle und dessen \(\lambda_0\) auf \(\Lambda_{\rm obs}\) ab.

**Präzisierung zur Einheit der älteren Amplitude:** Die Formel \(1/\xi^2\) selbst ist dimensionslos. Dok. 140/201 beschreiben \(\rho_0\) dabei als Vakuumamplitude, teils aber auch als Dichte/Energiedichte, ohne im zitierten kosmologischen Abschnitt die physikalische Feldskalierung anzugeben. Dok. 140 markiert seine kosmologischen Aussagen ausdrücklich als **[S]** und sagt, der kosmische Sektor werde im damaligen Korpus bewusst ausgeklammert. Deshalb ist die ältere Amplitudenformel ein relevanter Korpusfund, aber kein dimensionskonsistenter Wert für A142s \(E^4\)-Quelldichte. Auch \(\rho_{\rm DE}\approx\rho_0\xi^2=1\) ist ohne eine angegebene dimensionsbehaftete Brücke und den dokumentierten \(H_0\)-Anschluss keine numerische Vorhersage für \(\Lambda_{\rm obs}\).

#### Neue algebraische Querbeziehung: galaktische Übergangsskala und Abschlussskala

Die erweiterte Prüfung von Dok. 365, 391 und 312 zeigt eine vorhandene Skalenbrücke, die in der vorigen Zusammenfassung noch nicht ausdrücklich als Formel stand. Dok. 365 gibt \(a_0=cH_0/(2\pi)\); Dok. 312 definiert \(R_H=c/H_0\) und \(\Lambda^*=1/R_H^2\). Elimination von \(H_0\) ergibt unmittelbar
\[
a_0=\frac{cH_0}{2\pi}=\frac{c^2}{2\pi R_H}=\frac{c^2}{2\pi}\sqrt{\Lambda^*}.
\]
Die Dimension stimmt: \(c^2\sqrt{\Lambda^*}\) hat \(\mathrm{m\,s^{-2}}\). Mit \(H_0=66{,}82\,\mathrm{km\,s^{-1}\,Mpc^{-1}}\) folgen \(\Lambda^*=5{,}2176\times10^{-53}\,\mathrm{m^{-2}}\) und \(a_0=1{,}0332\times10^{-10}\,\mathrm{m\,s^{-2}}\); beide Seiten der Relation stimmen innerhalb der Rundung überein. Das ist eine algebraische Querbeziehung **[B]** zwischen einer galaktischen Übergangsskala und der kosmischen geometrischen Skala.

Ihre Reichweite ist genau zu begrenzen. Sie identifiziert weder eine Quelldichte noch einen dynamischen Mechanismus und enthält nicht Dok. 404s dimensionslosen Projektionsfaktor \(\kappa_{404}\) für \(\Lambda_{\rm obs}=\kappa_{404}\Lambda^*\). Außerdem ist \(H_0\) in der zugrunde liegenden Kette als geometrische Skala an den kosmologischen Bezug kalibriert; Dok. 312 bezeichnet den Exponenten 10 in \(H_0\propto\xi^{10}\) als Setzung (P20). Die Beziehung ist deshalb kein unabhängiger Test der gemeinsamen galaktisch-kosmologischen Dynamik. Sie ist eine **interne Skalenkonsistenz**: Wenn die FFGFT-Abschlussskala und Dok. 365s \(a_0\)-Relation gelten, folgt die eine Skala aus der anderen.

Die zeitliche Entwicklung ist relevant: Dok. 028 formuliert früher \(a_0/(cH_0)=\xi^{1/4}K_M\) mit einem am Messwert fixierten freien \(K_M\) und nennt die MOND-Herleitung ausdrücklich unvollständig. Die spätere Kette in Dok. 308/365 ersetzt diese Form durch \(a_0=cH_0/(2\pi)\), begründet über die kompakte Geometrie und die Unruh-Kopplung; sie hält aber die Kalibrierung des Exponenten für \(H_0\) fest. Diese neuere Kette ist daher stärker als die alte phänomenologische Relation, aber nicht vollständig parameterfrei aus erster Geometrie.

#### Algebraischer Gegencheck des gemeinsamen Potentials in Dok. 068

Dok. 068s zusätzlich gesetztes Potential \(\Phi(r)=-GM/r+\kappa_{068}r\) lässt sich direkt auf eine Kreisbahn prüfen. Für eine zentrale Newtonsche Potentialfunktion gilt \(v_c^2=r\,d\Phi/dr\), also
\[
v_c^2(r)=\frac{GM}{r}+\kappa_{068}r.
\]
Bei positivem konstantem \(\kappa_{068}\) wächst der zweite Term mit \(r\); asymptotisch ergibt sich \(v_c\propto r^{1/2}\), nicht ein flaches Außenplateau. Das Potential ist somit im angegebenen einfachen Umfang keine Herleitung der flachen Außenrotation. Es bleibt ein gemeinsamer gesetzter Vorschlag **[S]**, dessen konkrete galaktische und kosmologische Anpassung nicht gezeigt ist. Der Index \(068\) ist nötig: Dieses dimensionsbehaftete Potentialkoeffizientensymbol \(\kappa_{068}\) ist nicht Dok. 404s dimensionsloser Projektionsfaktor \(\kappa_{404}\); A142s \(\kappa\) im Term \(v^2=GM/r+\kappa r^2\) ist wiederum ein dritter Kontext.

Damit sind zwei bislang vermischte Arten von „Verbindung“ getrennt: **Skalenverbindung [B]** \(a_0=c^2\sqrt{\Lambda^*}/(2\pi)\) ist im Korpus algebraisch vorhanden; **gemeinsame Feld-/Quellenregel [S]** zwischen galaktischer Trägheit, kosmologischem Massenlauf und \(\Lambda_{\rm obs}\) bleibt offen. Der frühere Satz „keine Verbindung“ war ohne diese Unterscheidung zu weit. Die genaue Aussage lautet: Es gibt eine gemeinsame geometrische Skalenrelation, aber daraus folgt noch keine gemeinsame dynamische Quelle.

#### Präzisierung zum Gegencheck und zum Kalibrierstatus

Die numerische und algebraische Prüfung der Relation \(a_0=c^2\sqrt{\Lambda^*}/(2\pi)\) bestätigt die Gleichung. Die verkürzte Aussage „\(H_0\) ist kalibriert, nicht aus Geometrie hergeleitet“ braucht jedoch Nuance: Dok. 312/365 geben eine geometrische Skalenkette \(H_0=(\pi/2)c\xi^{10}/\bar\lambda_e\) an; das Korrekturregister P20/R53 hält zugleich fest, dass der Exponent 10 gesetzt bzw. an den kosmologischen Bezug kalibriert ist. Also ist die Relation innerhalb dieser Kette algebraisch **[B]**, während die vollständige unabhängige Herleitung der Skala aus erster Geometrie durch die gesetzte/kalibrierte Stufe begrenzt bleibt.

Zum Potential in Dok. 068 ist „harmonisch“ keine passende Bezeichnung: Ein Potential proportional zu \(r\) erzeugt eine konstante radiale Kraft; ein harmonischer Oszillator hätte ein Potential proportional zu \(r^2\) und eine Kraft proportional zu \(r\). Der belastbare Gegencheck lautet: Für positives konstantes \(\kappa_{068}\) wächst \(v_c^2\) asymptotisch proportional zu \(r\), für negatives \(\kappa_{068}\) wird \(v_c^2\) jenseits eines endlichen Radius negativ. Damit ist die eng gefasste Behauptung, dieses unveränderte Potential liefere ein asymptotisch flaches Außenplateau, **[X]**. Das ist keine Widerlegung jeder denkbaren gemeinsamen galaktisch-kosmologischen Dynamik und kein [X] für Dok. 068s allgemeinere Setzung; eine Anpassung über endliche Radien oder zusätzliche Terme wäre eine andere Modellfassung und müsste separat geprüft werden.

#### Dynamische Kette und effektives Newtonsches Profil aus Dok. 308

Der Korpus enthält eine Kandidaten-Dynamik, nicht nur die algebraische Skalenidentität. Dok. 308 setzt das galaktische Beschleunigungsgesetz
\[
 a=\sqrt{a_N^2+a_Na_0},\qquad a_0=2a_{\rm bg},\qquad
 a_{\rm bg}=\frac{c^2}{4\pi R_H}.
\]
Damit folgt innerhalb dieses Ansatzes \(a_0=c^2/(2\pi R_H)=cH_0/(2\pi)\). Die Skalenkette ist also mit dem postulierten bzw. abgeleiteten Trägheitsgesetz verbunden. Ihre Begründung ist jedoch nicht vollständig geschlossen: Dok. 308 markiert die Zyklenverdoppelung, Rindler-Sättigung und Unruh-Kopplung mit **[S]**; der Exponent 10 in der \(H_0\)-Kette ist laut Dok. 312/P20 gesetzt. Präzise lautet der Befund: **dynamischer Kandidat im Korpus vorhanden [S]**, algebraische Folgerung innerhalb der Kette **[B]**, unabhängige Herleitung der Mechanismusschritte offen **[S]**.

Ein zusätzlicher Vergleich mit der früheren \(\rho\propto r^{-2}\)-Rückrechnung ist möglich, wenn man Dok. 308s Beschleunigungsgesetz nur als Newtonsche Buchführung umschreibt. Für eine kugelsymmetrische baryonische Masse \(M_b\), die außerhalb des sichtbaren Systems näherungsweise konstant ist, gilt
\[
 a_N=\frac{GM_b}{r^2},\qquad
 M_{\rm eff}(r):=\frac{r^2a(r)}{G}
 =\sqrt{M_b^2+\frac{M_ba_0}{G}r^2}.
\]
Die dazugehörige Newtonsche Äquivalenzdichte ist definitionsgemäß
\[
 \rho_{\rm eff}(r)=\frac{1}{4\pi r^2}\frac{dM_{\rm eff}}{dr}
 =\frac{M_ba_0}{4\pi G\,r\sqrt{M_b^2+(M_ba_0/G)r^2}}.
\]
Für \(r\gg r_M:=\sqrt{GM_b/a_0}\) ergibt sich
\[
 M_{\rm eff}(r)\sim\sqrt{\frac{M_ba_0}{G}}\,r,\qquad
 \rho_{\rm eff}(r)\sim\frac{1}{4\pi r^2}\sqrt{\frac{M_ba_0}{G}},\qquad
 v^4\to GM_ba_0.
\]
Das ist ein algebraischer Zusammenhang **[B]**: Das Dok.-308-Trägheitsgesetz lässt sich im äußeren Bereich als Newtonsche Äquivalenzdichte mit \(r^{-2}\)-Verlauf darstellen und liefert flache Rotationskurven. Es erklärt, warum eine Rückrechnung auf \(\rho\propto r^{-2}\) dieselbe Kurvenform wiederfindet.

Diese \(\rho_{\rm eff}\) ist jedoch **keine** von der FFGFT vorhergesagte reale Materie- oder A142-Quelldichte: Sie ist per Definition die Newtonsche Masse, die dieselbe Beschleunigung nach Newton nachbildet. Dok. 308 deutet den Effekt als Trägheit, nicht als zusätzliche Haloquelle. Die Rechnung verbindet daher Dok. 308 mit der früheren Profilform auf der Ebene beobachtungsäquivalenter Kurven, aber nicht mit A142s physikalischem \(\rho\) oder dessen Torus-Eigenwert \(\lambda_0\). Diese Identifikation bleibt **[S]**; der Rückschluss von der Äquivalenzdichte auf einen realen Torus-Quellterm wäre ein Kategorienwechsel.

#### Exakter Amplitudenvergleich: Dok. 308 gegen Dok. 389/A142

Die vorherige Aussage „beide haben im Außenbereich \(r^{-2}\)“ lässt sich schärfen. Dok. 308 gibt für eine punktförmig angenäherte baryonische Masse \(M_b\) im äußeren Regime \(v_f^4=GM_ba_0\). Die von diesem Beschleunigungsgesetz Newtonsch äquivalent gemachte Dichte ist exakt
\[
\rho_{308,\rm eff}(r)=\frac{1}{4\pi r^2}\frac{d}{dr}\!\left(\frac{r^2a(r)}G\right).
\]
Setzt man dieselbe Tully--Fisher-Grenzrelation \(v_f^4=GM_ba_0\) ein, erhält man asymptotisch
\[
\rho_{308,\rm eff}(r)\sim\frac{1}{4\pi r^2}\sqrt{\frac{M_ba_0}{G}}
=\frac{v_f^2}{4\pi G r^2}
=\rho_{389}(r).
\]
Die **Außenamplitude stimmt ebenfalls exakt** mit Dok. 389s rückwärts aus der flachen Kurve bestimmten Quelldichte überein, nicht nur der Exponent. Für A142 auf dasselbe rekonstruierte \(m\propto r^{\epsilon}\) angewandt bleibt \(\rho_{142}/\rho_{389}=1+\epsilon\), mit \(\epsilon=v_f^2/c^2\); bei \(200\,\mathrm{km/s}\) ist das ein relativer Unterschied von \(4{,}45\times10^{-7}\).

Diese Übereinstimmung ist aber **keine unabhängige Bestätigung** der beiden Theorien: \(\rho_{308,\rm eff}\) ist per Newtonscher Inversion definiert, und die Amplitudengleichheit folgt genau aus derselben Tully--Fisher-Grenzrelation, die das Außenprofil festlegt. Bei endlichem Radius gibt es zudem einen Übergang. Mit \(r_M=\sqrt{GM_b/a_0}\) gilt für die Punktmassenform
\[
\frac{\rho_{308,\rm eff}}{\rho_{389}}=\frac{1}{\sqrt{1+(r_M/r)^2}}\longrightarrow 1\quad(r/r_M\to\infty).
\]
Für die illustrative Wahl \(v_f=200\,\mathrm{km/s}\), \(H_0=66{,}82\,\mathrm{km\,s^{-1}\,Mpc^{-1}}\) und \(M_b=v_f^4/(Ga_0)\) ergibt sich \(r_M=12{,}55\,\mathrm{kpc}\); bei \(r=r_M,10r_M,100r_M\) sind die Verhältnisse \(0{,}7071,0{,}9950,0{,}99995\). Die Masse wurde hier aus der BTFR-Beziehung gewählt, nicht unabhängig aus einer Galaxienmessung. Das Prüfskript `massenlauf_dok308_vs_dok389.py` reproduziert diese Werte.

**Ergebnis:** Das ist eine exakte asymptotische **Darstellungsäquivalenz [B]** zwischen Dok. 308s Inertialgesetz und Dok. 389s Newtonscher Quellrekonstruktion unter derselben BTFR-Bedingung. Es macht die frühere Rückrechnung verständlicher, liefert aber keinen unabhängigen Vorwärtsbeleg, keine reale dunkle Materiedichte und keine Gleichsetzung mit A142s fundamentaler Quelle. Diese physikalische Identifikation bleibt **[S]**.

#### Unabhängiger Galaxienvergleich aus den Dok.-308-Skripten

Die bisherige Beispielmasse \(M_b=v_f^4/(Ga_0)\) war aus der Tully--Fisher-Grenzrelation zurückgerechnet und deshalb kein unabhängiger Test. Im Repository gibt es zusätzlich einen echten Vorwärtsvergleich: `ffgft_308_p36_stufeC2_rotationskurven.py` setzt baryonische Massen und Scheibenradien für DDO 154, NGC 3198 und die Milchstraße als deklarierte externe Eingaben ein (mit Literaturverweisen im Skript) und vergleicht die daraus berechneten Geschwindigkeiten mit den dort notierten Beobachtungswerten. Diese Inputs werden im Code nicht aus der Tully--Fisher-Relation bestimmt.

Die unabhängige Reproduktion benutzt dieselben Inputs und wertet sowohl die in Dok. 308s Text angegebene quadratische Relation als auch die im C2-Skript verwendete Simple-\(\mu\)-Interpolation aus:

| Galaxie | beobachtet | quadratische Relation | Simple-\(\mu\)-Skript |
|---|---:|---:|---:|
| DDO 154 | 47,0 km/s | 47,1 km/s (Ratio 1,001) | 46,9 km/s (0,998) |
| NGC 3198 | 150,0 km/s | 120,6 km/s (0,804) | 120,1 km/s (0,801) |
| Milchstraße | 220,0 km/s | 179,8 km/s (0,817) | 175,1 km/s (0,796) |

Das bestätigt den guten DDO-154-Vergleich mit den deklarierten Massen und zeigt zugleich die ungelösten Spiralabweichungen. Die beiden Übergangsgesetze sind nicht exakt dieselbe Interpolationsform: Der Text von Dok. 308 schreibt \(a=\sqrt{a_N^2+a_Na_0}\), während das C2-Skript \(a\,\mu(a/a_0)=a_N\) mit \(\mu(x)=x/\sqrt{1+x^2}\) löst; die letztere Interpolationsform ist im Skript als verbleibende Setzung P36-B bezeichnet. Ihre Ausgaben liegen hier nahe beieinander, aber sie dürfen nicht als dieselbe Gleichung ausgegeben werden.

Die reale Datenprobe ist daher **ein empirischer Modellvergleich mit den im Korpus deklarierten baryonischen Inputs**, während die asymptotische Gleichheit \(\rho_{308,\rm eff}\sim\rho_{389}\) weiterhin nur eine algebraische Äquivalenz bleibt. Der erfolgreiche DDO-Punkt testet das Trägheitsgesetz mit dessen festgelegtem \(a_0\); er testet nicht, ob \(\rho_{\rm eff}\) eine reale A142-Quelle ist. Bei den Spiralgalaxien reicht eine angenommene Unsicherheit von 30 % in \(M_b\) nicht, um rund 20 % Geschwindigkeitsdefizit zu erklären: Wegen \(v\propto M_b^{1/4}\) entsprechen +30 % Masse nur +6,8 % Geschwindigkeit und -30 % Masse -8,5 %. Das stimmt mit der strengeren Rechnung im aktuellen Haupttext von Dok. 308 überein; eine gegenteilige Kurzformulierung im C2-README ist quantitativ zu großzügig.

**Codeprüfhinweis:** `ffgft_308_p36_stufeA_a0_anker.py` berechnet \(H_0\) intern korrekt und damit auch \(a_0=cH_0/(2\pi)\), druckt aber durch die Umrechnung `H0 * kpc / 1e3` den Wert \(0{,}0668\) statt \(66{,}82\) km s\(^{-1}\) Mpc\(^{-1}\) aus. Für diese Umrechnung muss die Mpc-Länge durch 1000 geteilt werden; der verwendete Faktor `kpc` ist bereits 1000-mal kleiner als eine Mpc. Der Fehler betrifft die gedruckte Anzeige, nicht das interne SI-\(H_0\) oder den daraus berechneten \(a_0\). Die bestehenden Korpusdateien wurden nicht geändert. Die Reproduktion und der Formelvergleich stehen in `massenlauf_dok308_empirischer_abgleich.py`.

Der Dreigalaxienvergleich ist bewusst als begrenzter Test zu lesen: Das C2-Skript wertet für jede Scheibe die Geschwindigkeit bei \(r=8R_d\) aus und stellt sie einem einzelnen notierten \(v_{\rm obs}\) gegenüber. Es ist kein Fit der vollständigen Rotationskurven und enthält keine radialen Fehlerbalken oder Kovarianzen. Die Resultate belegen daher den angegebenen Größenordnungsvergleich, nicht eine globale statistische Validierung des Modells.

#### Korrektur zur Regimeeinordnung des unabhängigen Galaxienvergleichs

Die spätere Zusammenfassung ordnet den guten DDO-154-Punkt dem Deep-MOND-Regime und die Spiralabweichungen dem Übergangsbereich zu. Für den tatsächlich geprüften Radius \(r=8R_d\) ist diese Einordnung zu pauschal. Aus denselben deklarierten Massen und Scheibenradien ergeben sich
\[
 a_N/a_0=0{,}02432\quad(\text{DDO 154}),\qquad
 0{,}03138\quad(\text{NGC 3198}),\qquad
 0{,}27284\quad(\text{Milchstraße}).
\]
DDO 154 **und NGC 3198** liegen an diesem Prüfpunkt klar unter \(a_0\); insbesondere kann die etwa 20-%-Abweichung von NGC 3198 nicht pauschal der Übergangsinterpolation zugeschrieben werden. Die Milchstraße liegt näher am Übergang, aber ebenfalls bei \(a_N<a_0\). Die beiden konkret verglichenen Übergangsvorschriften sagen bei NGC 3198 außerdem fast dasselbe voraus (120,6 gegen 120,1 km/s) und verfehlen beide die eingetragene Beobachtung von 150 km/s. Untersucht wurden genau zwei Formeln, keine ganze Klasse möglicher Interpolationen.

Der Vergleich bleibt ein **unabhängiger, aber begrenzter Test** im Sinne des Codepfads: \(M_b\), \(R_d\) und \(v_{\rm obs}\) werden als deklarierte externe Eingaben eingelesen, nicht aus der getesteten Tully--Fisher-Beziehung berechnet. Die konkreten Quellenwerte wurden in dieser Runde nicht extern neu validiert. Ein einzelner Auswerteradius je Galaxie und der vorgegebene baryonische Masseneinsatz begrenzen die Aussage; die Spiralabweichung bleibt mit den im Haupttext genannten Unsicherheiten nicht erklärt. Das C2-README darf nicht so gelesen werden, als erkläre eine 30-%-Unsicherheit in \(M_b\) einen rund 20-%-Geschwindigkeitsfehler.

Die falsche \(H_0\)-Anzeige in `ffgft_308_p36_stufeA_a0_anker.py` wurde am 14. Dezember 2026 korrigiert: Das Skript verwendet nun explizit \(1\,\mathrm{Mpc}=1000\,\mathrm{kpc}\) in der Einheitenumrechnung. Der erneut ausgeführte Code gibt \(H_0=66{,}8209\) km s\(^{-1}\) Mpc\(^{-1}\) aus; der interne SI-Wert und \(a_0\) bleiben unverändert. Das Vergleichsskript gibt zusätzlich die drei \(a_N/a_0\)-Werte aus.

**Status präzisiert:** unabhängiger Ein-Punkt-pro-Galaxie-Vergleich mit Literaturinputs **[B]** als dokumentierter Rechenbefund; erfolgreicher DDO-154-Punkt, deutliche und ungeklärte NGC-3198/Milchstraßen-Abweichungen **[B]** für genau diese Eingaben und Interpolationen; Erklärung der NGC-Abweichung durch den Übergangsbereich **[S]** und durch die getesteten zwei Interpolationen nicht gestützt. Eine allgemeine Aussage über die gesamte MOND-/FFGFT-Interpolationsfamilie folgt daraus nicht.

#### Nachtrag: NGC 3198, Regime und Geltungsbereich der Schlussfolgerung

Die eingehende Einordnung ist für den im C2-Skript verwendeten Auswerteradius \(r=8R_d\) bestätigt: Mit den dort deklarierten Inputs ist \(a_N/a_0=0{,}02432\) für DDO 154 und \(0{,}03138\) für NGC 3198. Beide Auswertepunkte liegen deutlich unter \(a_0\) und nahe beieinander; die Formulierung, die NGC-Abweichung komme einfach daher, dass Spiralen hier im Übergangsbereich lägen, ist für diesen Testpunkt falsch. Die Milchstraße liegt mit \(a_N/a_0=0{,}27284\) weniger tief, aber ebenfalls unter \(a_0\).

Für NGC 3198 liefern genau die zwei geprüften Vorschriften \(120{,}6\) und \(120{,}1\) km/s statt der eingetragenen \(150\) km/s, also rund 19,6–19,9 % Defizit. Ihre Differenz von rund 0,4 % erklärt dieses Defizit nicht. **Das schließt eine Erklärung durch den Unterschied dieser beiden konkreten Vorschriften aus; es schließt nicht jede denkbare Interpolationsform aus.** Der C2-Vergleich testet zwei Formeln und je einen Radius pro Galaxie, keine ganze Familie und keine vollständige Rotationskurve.

Die Massen und Scheibenradien werden im Prüfskript als Eingaben aus benannten Literaturquellen übernommen, also nicht aus der zu prüfenden Tully--Fisher-Gleichung berechnet. Das macht den Codepfad unabhängig von dieser Relation **[B]**. Ob die einzelnen Werte, Entfernungs-/Neigungsannahmen und die Radiuszuordnung für alle drei Fälle extern korrekt übernommen wurden, ist in dieser Prüfung nicht verifiziert **[S]**. Entsprechend bleibt die Ursache des NGC-3198-Defizits offen; die Aussage, es müsse eine bestimmte andere Ursache haben, wäre stärker als die vorliegenden Rechnungen.

Die korrekte Statusfassung lautet: Bei DDO 154 passt die Modellgeschwindigkeit am ausgewerteten Punkt gut; bei NGC 3198 liegt ein deutlicher Fehlbetrag vor, obwohl der Modellpunkt ebenfalls klar unter \(a_0\) liegt. Beide Befunde sind **[B]** für die deklarierten Inputs und die getesteten Formeln. Die Verallgemeinerung auf alle MOND-/FFGFT-Interpolationen, die Qualität der Quelleninputs und die Erklärung der Abweichung bleiben **[S]**. Der H\(_0\)-Anzeige-Codefehler ist inzwischen korrigiert und im vorigen Abschnitt dokumentiert.

#### Externe Quellenprüfung mit SPARC-Komponenten — Korrektur des NGC-3198-Punkts

Die Eingabewerte des C2-Skripts wurden gegen den offiziellen SPARC-Katalog und die dort verlinkten Newtonschen Massenmodelle geprüft. SPARC weist für DDO 154 $D=4{,}04$ Mpc, $R_d=0{,}37$ kpc, $L_{3.6}=0{,}053\times10^9L_\odot$, $M_{HI}=0{,}275\times10^9M_\odot$ und $V_{flat}=47{,}0\pm1{,}0$ km/s aus. Für NGC 3198 stehen dort $D=13{,}80\pm1{,}40$ Mpc (Cepheiden), $R_d=3{,}14$ kpc, $L_{3.6}=38{,}279\times10^9L_\odot$, $M_{HI}=10{,}869\times10^9M_\odot$ und $V_{flat}=150{,}1\pm3{,}9$ km/s. Die SPARC-Massenmodelltabelle gibt $V_{gas}$ einschließlich Heliumfaktor 1,33 und $V_{disk}$ für $\Upsilon_*=1$ an; ihre angegebenen Fehler für $V_{obs}$ umfassen keine systematischen Neigungsfehler. Quellen: [SPARC-Katalog und Beschreibung](https://astroweb.cwru.edu/SPARC/), [Tabelle 1](https://astroweb.cwru.edu/SPARC/SPARC_Lelli2016c.mrt), [Newtonsches Massenmodell, Tabelle 2](https://astroweb.cwru.edu/SPARC/MassModels_Lelli2016c.mrt), Lelli, McGaugh & Schombert (2016), [DOI 10.3847/0004-6256/152/6/157](https://doi.org/10.3847/0004-6256/152/6/157).

Mit dem in der SPARC-Literatur üblichen, hier ausdrücklich als Annahme behandelten $\Upsilon_*=0{,}5\,M_\odot/L_\odot$ und $M_{gas}=1{,}33M_{HI}$ folgen die Gesamtbaryonenmassen $M_b=0{,}392\times10^9M_\odot$ (DDO 154) und $M_b=33{,}595\times10^9M_\odot$ (NGC 3198). Der erste Wert liegt nahe dem im C2-Skript verwendeten $0{,}350\times10^9M_\odot$; der zweite ist mehr als doppelt so groß wie dessen $15\times10^9M_\odot$. Der verwendete Wert $R_d=3{,}17$ kpc für NGC 3198 stimmt mit SPARC (3,14 kpc) überein. Für DDO 154 ist $R_d=0{,}55$ kpc nicht identisch mit der SPARC-3,6-$\mu$m-Sternscheibe (0,37 kpc), liegt aber nahe älteren optischen Sternscheiben-Skalenlängen um 0,5 kpc; diese Größen dürfen nicht ohne Zusatzannahme als derselbe baryonische Gesamtscheibenmaßstab behandelt werden. Carignan & Beaulieu (1989) geben für die optische Sternscheibe 0,5 kpc an: [Originalarbeit](https://doi.org/10.1086/168167).

Die Quellenangabe van Albada et al. (1985) belegt die NGC-3198-Rotationskurve und ein maximales Scheibenmodell, aber nicht eindeutig die im C2-Code als **Gesamtbaryonenmasse** eingesetzten $1{,}5\times10^{10}M_\odot$. Die Arbeit nennt $M_{HI}=4{,}8\times10^9M_\odot$, eine Scheiben-Skalenlänge von 2,68 kpc und ein maximales Scheiben-$M/L_B\leq3{,}6$; sie berichtet außerdem die dynamische Gesamtmasse innerhalb 30 kpc, nicht eine Gesamtbaryonenmasse von $1{,}5\times10^{10}M_\odot$. Sie setzt die historische Entfernung $D=9{,}2$ Mpc bei $H_0=75$ km s$^{-1}$ Mpc$^{-1}$ an. Eine plausible, aber im C2-Skript nicht dokumentierte Erklärung für den Unterschied zur modernen SPARC-Baryonenmasse ist deshalb die Distanzskalierung: $33{,}595\times(9{,}2/13{,}8)^2=14{,}93$, praktisch der C2-Wert 15 Milliarden Sonnenmassen. Das beweist nicht, dass der konkrete C2-Massenwert genau so hergeleitet wurde. Zugleich liegt das C2-$R_d=3{,}17$ kpc nahe der modernen 13,8-Mpc-SPARC-Skala und nicht der historischen 2,68-kpc-Skala. Der alte Test mischt damit möglicherweise Masse und Radius aus unterschiedlichen Distanzkonventionen. Referenz: [van Albada et al. (1985), Originalarbeit](https://doi.org/10.1086/163375).

Für die direkte Komponentenprüfung wird an jedem SPARC-Radius statt einer kugelsymmetrischen Exponential-Ersatzmasse $V_b^2(r)=V_{gas}(r)|V_{gas}(r)|+\Upsilon_*V_{disk}^2(r)$ und $a_N(r)=V_b^2(r)/r$ verwendet. Das Vorzeichen von $V_{gas}$ bleibt erhalten, weil SPARC in inneren Bereichen auch nach außen gerichtete Gasbeiträge ausweist. Bei $r=8R_d$ mit SPARC-$R_d$, linear zwischen benachbarten Messpunkten interpoliert, ergibt die in Dok. 308 stehende quadratische Vorschrift $V=41{,}49$ km/s gegenüber $V_{obs}=42{,}00$ km/s für DDO 154 und $V=146{,}72$ km/s gegenüber $V_{obs}=149{,}47$ km/s für NGC 3198. Die C2-Simple-$\mu$-Form liefert an diesen Punkten 41,33 bzw. 145,57 km/s. Damit verschwindet das frühere NGC-Defizit von rund 20 % im einzelnen äußeren Vergleichspunkt, wenn die SPARC-Baryonenkomponenten und $\Upsilon_*=0{,}5$ statt des unvalidierten Gesamtmassen-Ersatzwertes verwendet werden. Die zugehörigen $a_N/a_0$-Werte betragen 0,0323 und 0,0677.

Das ist **kein** Nachweis einer vollständigen Rotationskurvenübereinstimmung. Eine direkte Anwendung derselben festen Vorschriften auf alle 12 DDO-154- und 43 NGC-3198-SPARC-Punkte ergibt für die quadratische Vorschrift deskriptiv $\chi^2/N=8{,}02$ bzw. 18,00; für die Simple-$\mu$-Form 8,29 bzw. 33,66. Diese Zahlen sind keine formalen Gütewerte, da die hier benutzten SPARC-Fehler nur zufällige Geschwindigkeitsfehler umfassen, systematische Neigungsfehler und Kovarianzen fehlen und $\Upsilon_*=0{,}5$ festgesetzt wurde. Sie zeigen aber, dass die Übereinstimmung an $8R_d$ nicht auf die ganze Kurve übertragen werden darf. Das Prüfskript sparc_dok308_quadratur.py enthält die transkribierten SPARC-Punkte, Formeln und Reproduktion.

Die Übereinstimmung am NGC-3198-Einzelpunkt hängt sichtbar von $\Upsilon_*$ ab: an $8R_d$ ergibt die quadratische Vorschrift bei $\Upsilon_*=0{,}2$ rund 128,5 km/s und bei $\Upsilon_*=0{,}8$ rund 160,5 km/s, gegenüber 149,5 km/s beobachtet. $\Upsilon_*=0{,}5$ ist eine verbreitete populationssynthese-motivierte SPARC-Wahl und minimiert zugleich die Streuung der BTFR; deshalb ist die Reproduktion nicht aus der individuellen BTFR-Masse zurückgerechnet, aber eine streng statistische Unabhängigkeit von jeder BTFR-Kalibrierung ist damit nicht behauptet.

**Korrigierter Status:** Der vorherige Befund „NGC 3198 verfehlt die Relation am einzelnen äußeren Punkt um rund 20 %“ gilt nur für den C2-Ersatzansatz mit $M_b=1{,}5\times10^{10}M_\odot$, $R_d=3{,}17$ kpc und kugelsymmetrischem Exponential-$M(<r)$. Er ist kein verifizierter SPARC-Gesamtbaryonentest. Eine historische Distanzskalierung kann den Massenwert plausibel erklären, während das C2-Skript möglicherweise einen modernen Radius einsetzt. Mit konsistenten SPARC-Komponenten liegt die quadratische Vorhersage am $8R_d$-Punkt rund 1,8 % unter dem interpolierten Beobachtungswert. Dass die geprüfte feste Vorschrift die vollständigen Kurven nicht gut beschreibt, bleibt ein konkreter **[B]**-Befund für die gewählten SPARC-Daten und $\Upsilon_*=0{,}5$; Ursache, Robustheit gegenüber Neigungs-/M/L-Unsicherheiten und Eignung anderer Interpolationsformen bleiben **[S]**. Die Auswahl von $\Upsilon_*=0{,}5$ ist keine Anpassung an diesen Einzelpunkt, aber auch keine parameterfreie FFGFT-Vorhersage.
#### Was an der vollen NGC-3198-Kurve nicht passt

Die vollständige SPARC-Probe zeigt ein radiales Residuenmuster, nicht bloß eine einheitliche Geschwindigkeitsnormierung. Bei fester quadratischer Vorschrift und M/L*=0,5 sagt die Rechnung für NGC 3198 bei 10,04 kpc 137,49 statt 152,00 km/s voraus (−9,5 %), bei 26,10 kpc 147,37 statt 149,00 km/s (−1,1 %) und bei 44,08 kpc 156,89 statt 149,00 km/s (+5,3 %). Das Residuum wechselt also sein Vorzeichen. Eine bloße globale Korrektur der baryonischen Gesamtmasse kann dieses Muster nicht beseitigen.

Man kann für jeden Messpunkt diagnostisch nach der jeweils nötigen Größe von a0 auflösen. Aus a_obs=V_obs^2/r und a_obs^2=a_N^2+a_N a0 folgt a0(r)=(a_obs^2-a_N^2)/a_N. Bei festem M/L*=0,5 ergeben die drei Punkte a0(r)/a0=1,629; 1,048; 0,808. Ebenso würde ein punktweiser Ausgleich über M/L* nacheinander etwa 0,703; 0,533; 0,299 erfordern. Diese Werte sind keine neuen Modellparameter und keine Fits; sie zeigen nur, dass die feste Vorschrift mit einem einzigen a0 und einem einzigen M/L* an den drei ausgewählten Radien nicht zugleich exakt trifft. Die gesamte Kurvenabweichung bleibt deshalb **[B]** als begrenzter Zahlenbefund bestehen; ihre physikalische Ursache bleibt **[S]**.

#### Statuskorrektur zur Distanzskalen-Deutung

Die Gleichung 33,595×(9,2/13,8)^2=14,93 und die Einträge 9,2 Mpc in van Albada et al. sowie 13,8 Mpc in SPARC sind überprüfbare **[B]**-Befunde. Dass genau diese Skalierung den C2-Massenwert erzeugt hat, ist dagegen **[S]**: Das C2-Skript dokumentiert diese Rechenkette nicht. Auch die mögliche Mischung der Distanz-/Photometriekonventionen ist eine plausible Diagnose **[S]**, keine festgestellte Ursache. Entsprechend wird die frühere 20-%-Abweichung durch den konsistenten SPARC-Einzelpunktvergleich korrigiert, aber ihre historische Entstehung nicht als geklärt ausgegeben. Die detaillierte Ausgabe steht in sparc_dok308_quadratur.py.

#### Präzisierung: globale Massennormierung und stellare M/L-Wahl

Die Aussage „eine falsche M/L-Wahl erzeugt nur einen konstanten Faktor“ wäre zu grob. $\Upsilon_*$ multipliziert nur den stellaren Scheibenbeitrag; der Gasbeitrag hat ein anderes Radialprofil. Daher muss eine Änderung von $\Upsilon_*$ die vorhergesagte Geschwindigkeit nicht überall um denselben Prozentsatz ändern.

Davon getrennt lässt sich eine globale Normierung aller baryonischen Beiträge prüfen. Setzt man $a_N\mapsto s\,a_N$ in der festen quadratischen Vorschrift und löst an jedem Messpunkt nach $s$, erhält man bei 10,04, 26,10 und 44,08 kpc die Faktoren 1,381, 1,042 und 0,818. Es gibt somit keine einzelne globale baryonische Normierung, die diese drei NGC-3198-Punkte unter der festen Vorschrift exakt trifft. Der punktweise Ausgleich über einen konstanten stellaren Wert liefert entsprechend $\Upsilon_*=0{,}703$, 0,533 und 0,299. Diese Zahlen sind keine gemessenen M/L-Werte und belegen keine physikalische Unmöglichkeit eines radial variierenden Sternprofils; sie zeigen nur, dass ein einziger konstanter $\Upsilon_*$-Wert unter den hier verwendeten Komponenten und der festen quadratischen Vorschrift die drei Punkte nicht exakt zugleich trifft. Fehlerbalken und systematische Neigungsunsicherheiten sind dabei nicht in den exakten Punktbedingungen berücksichtigt.

Damit ist der **[B]**-Befund enger formuliert: Unter den getesteten festen Eingaben wechselt das Residuum das Vorzeichen; weder eine gemeinsame baryonische Normierung noch ein einziger konstanter $\Upsilon_*$-Wert kann alle drei ausgewählten Punkte exakt angleichen. Ob diese Formabweichung aus der Beschleunigungsvorschrift, dem verwendeten baryonischen Profil, Messsystematiken oder anderen Effekten stammt, bleibt **[S]**. Die Distanzskalierung bleibt ebenfalls eine plausible Erklärung der Eingabeherkunft, nicht die nachgewiesene Ursache des früheren Fehlbetrags. Das erweiterte Prüfskript gibt die erforderlichen Faktoren aus.

Auch ein begrenzter Fehlerbalkencheck ändert den Befund für diese drei Punkte nicht: Die aus den tabellierten zufälligen Geschwindigkeitsfehlern abgeleiteten M/L*-Intervalle lauten 0,673–0,734, 0,493–0,575 und 0,230–0,372; sie haben keine gemeinsame Schnittmenge. Für eine gemeinsame Skalierung aller baryonischen Beiträge ergeben sich entsprechend 1,324–1,438, 0,991–1,096 und 0,755–0,884, ebenfalls ohne gemeinsame Schnittmenge. Das ist weiterhin kein formaler statistischer Ausschluss, weil insbesondere systematische Unsicherheiten der Neigung fehlen; es zeigt nur, dass die drei Punkte im festen Modell nicht einmal mit den jeweils tabellierten zufälligen Fehlern durch ein gemeinsames M/L* oder eine gemeinsame Massenormierung in Deckung gebracht werden.

#### Neigungsfehler: globale Sensitivität und Reichweite

SPARC Tabelle 1 führt für NGC 3198 eine Neigung von $i=73^\circ\pm3^\circ$ auf. Die Geschwindigkeitsfehler in Tabelle 2 schließen systematische Neigungsfehler ausdrücklich aus. Bei unveränderten gemessenen Dopplerverschiebungen gilt $V_{obs}=V_{los}/\sin i$; eine Änderung von $i$ skaliert deshalb alle $V_{obs}$ derselben Galaxie gemeinsam. Für $70^\circ\le i\le76^\circ$ ergibt sich gegenüber $73^\circ$ der globale Geschwindigkeitsfaktor $\sin73^\circ/\sin i=1{,}0177$ bis $0{,}9856$, also etwa $+1{,}77\%$ bis $-1{,}44\%$. Das ist eine erste, vollständig korrelierte Geometriesensitivität der beobachteten Kurve, keine unabhängige Vergrößerung jedes Punktfehlers.

Bei festgehaltenen SPARC-Komponenten, $\Upsilon_*=0{,}5$ und den drei oben ausgewählten Radien bleibt der Vorzeichenwechsel auch an beiden Enden des angegebenen $1\sigma$-Neigungsbereichs bestehen: Die Modellresiduen relativ zu $V_{obs}(i)$ betragen für $i=70^\circ$ ungefähr $-11{,}1\%$, $-2{,}8\%$, $+3{,}5\%$ und für $i=76^\circ$ ungefähr $-8{,}2\%$, $+0{,}4\%$, $+6{,}8\%$. Damit ist **[B]** belegt, dass eine gemeinsame reine Deprojektionsskalierung innerhalb dieses Bereichs und bei festgehaltenen Komponenten die drei Punktresiduen nicht alle in dieselbe Richtung bringen kann. Das belegt nicht, dass Neigung allgemein als Ursache ausgeschlossen ist: Die Komponenten und weitere Modellparameter wurden dabei nicht gemeinsam angepasst.

Als zusätzliche, ausdrücklich bedingte Profildiagnostik wurde das ganze NGC-3198-SPARC-Profil über eine gemeinsame Neigung $61^\circ\le i\le85^\circ$ und einen gemeinsamen $0{,}1\le\Upsilon_*\le1{,}0$ abgetastet. Für jede Neigung wurden $V_{obs}$ und seine tabellierten zufälligen Fehler mit $\sin73^\circ/\sin i$ skaliert; eine Gauß-Strafe $((i-73^\circ)/3^\circ)^2$ wurde hinzugefügt. Die SPARC-Komponentenkurven blieben jedoch auf der Kataloggeometrie fixiert. Das Rasterminimum liegt bei $i=63{,}10^\circ$, $\Upsilon_*=0{,}780$ und $\chi^2+\chi^2_i=126{,}25$ (gegenüber $\chi^2=774{,}03$ bei $i=73^\circ$, $\Upsilon_*=0{,}5$ ohne Neigungsstrafe). Dieses bedingte Ergebnis zeigt eine starke Präferenz des vereinfachten Fits für eine kleinere Neigung und größere stellare Normierung; es ist keine belastbare Neigungsbestimmung und keine formale Güteprüfung. Insbesondere liegen die Minimierer deutlich außerhalb des katalogisierten $1\sigma$-Neigungsbereichs, und die dynamischen Komponenten wurden nicht passend zur geänderten Geometrie neu berechnet. Deshalb kann dieses Profil weder die Neigung als Erklärung bestätigen noch ausschließen.

Für eine formale gemeinsame Likelihood müssen die Neigungsabhängigkeit der SPARC-Komponenten, mögliche Kovarianzen zwischen Radien und ein begründetes Prior für $\Upsilon_*$ konsistent behandelt werden. SPARC hält fest, dass eine Neigungsänderung bei nicht stark verwundener H-I-Scheibe die Normierung von $V_{obs}$ ändert, nicht dessen Form; zugleich beschreibt die SPARC-Auswertungsmethode, dass die Neigung auch zur Korrektur der Photometrie und damit zur baryonischen Oberflächendichte verwendet wird. Die eingetragenen Komponentenprofile sind folglich für die Katalogannahme berechnet und dürfen bei einer geänderten Neigung nicht ungeprüft als vollständige Neuberechnung gelten. Die Frage, ob diese Komponentenänderung das Residuenmuster ändert, ist bislang nicht ausgerechnet und bleibt **[S]**. Die 1-$\sigma$-Intervalle oben sind bedingt auf $i=73^\circ$ und enthalten nur die tabellierten zufälligen Fehler. Eine formale Gesamtprüfung ist nicht berechnet. Quellen: [Lelli, McGaugh & Schombert (2016), SPARC-Massmodelle, Fehlerbudget und Komponentendefinition](https://iopscience.iop.org/article/10.3847/0004-6256/152/6/157); [SPARC-Dokumentation zu Rohphotometrie und neigungskorrigierten Massmodellen](https://astroweb.case.edu/SPARC/); [SPARC-Rotationskurven-Anleitung](https://astroweb.case.edu/ssm/mond/mondprocedure.html). Das Rasterprofil ist in `sparc_dok308_quadratur.py` reproduzierbar.

**Statusgrenze:** Ausgeschlossen ist hier nur die eng definierte Erklärung „eine reine gemeinsame Skalierung von $V_{obs}$ bei unveränderten SPARC-Komponenten beseitigt bei den drei geprüften Radien den Vorzeichenwechsel“ **[B]**. Die physikalische Neigungsvariation betrifft in der SPARC-Prozedur sowohl die Geschwindigkeitsdeprojektion als auch die Korrektur der Photometrie zur Oberflächendichte. Dass die so konsistent neu berechneten baryonischen Komponenten das Residuenmuster verändern oder nicht verändern, bleibt **[S]**. Die Komponenten-Neuprojektion ist in dieser Rechnung nicht durchgeführt worden; „nicht durchgeführt“ ist ein **[B]**-Methodenbefund, keine **[X]**-Aussage über das Ergebnis einer solchen Neuberechnung.

Die Behauptung „die bisherige Rechnung mit festen Komponenten ist eine vollständige Neigungsprüfung“ ist für den dokumentierten Rechenweg **[X]**: Photometrie und Komponenten wurden gerade nicht mit $i$ variiert. Der Methodenbefund „Komponenten-Neuprojektion nicht ausgeführt“ ist **[B]**; die Auswirkung einer solchen Neuberechnung bleibt **[S]**. Die publizierte Kurzformel $S(r)=S_{obs}(r)/\cos i$ bestimmt die Oberflächenhelligkeitskorrektur, aber für eine neue Rotationskomponente muss daraus erst eine räumliche Dichteverteilung festgelegt und die entsprechende Poisson-Gleichung gelöst werden. Ein pauschaler Kosinusfaktor direkt auf die tabellierten Geschwindigkeitsbeiträge wäre ohne diese Zwischenschritte keine verifizierte Neuprojektion.

**Modelltreue beim nächsten Schritt:** Nach der Poisson-Neuberechnung muss für den FFGFT-Test die in Dok. 308 geprüfte Relation $a^2=a_N^2+a_Na_0$ verwendet werden, mit $a_N=V_b^2/r$ und $V^2=ra$. Sie ergibt unmittelbar $a=\sqrt{a_N^2+a_Na_0}$. Falls sie als MOND-artige Funktion geschrieben wird, ist $x=a/a_0$ implizit und $a_N=a\,\mu_{\rm eff}(x)$ mit
\[
1=\mu_{\rm eff}^2+\frac{\mu_{\rm eff}}{x},\qquad
\mu_{\rm eff}(x)=\frac{\sqrt{1+4x^2}-1}{2x}.
\]
Diese Funktion folgt algebraisch aus der quadratischen FFGFT-Relation. Achtung zur Herleitung: Aus $a_N=\mu_{\rm eff}a$ folgt nach Division durch $a^2$ die Gleichung $1=\mu_{\rm eff}^2+\mu_{\rm eff}/x$; die gelegentlich notierte Zwischenzeile $\mu_{\rm eff}^2=1+\mu_{\rm eff}/x$ ist **[X]** als algebraische Gleichung (falsches Vorzeichen), auch wenn die dort angegebene Endformel die richtige positive Lösung der korrekt umgestellten quadratischen Gleichung ist. Eine andere Interpolationsfunktion, etwa die separat im Prüfskript geführte Simple-$\mu$-Variante, wäre ein Vergleichsmodell und darf nicht stillschweigend an deren Stelle treten. Die vollständige Neigungsrechnung muss daher zuerst $V_{gas}(r;i)$ und $V_{disk}(r;i)$ aus den neigungskorrigierten Dichteprofilen bestimmen, daraus $a_N(r;i,\Upsilon_*)$ bilden und erst dann die FFGFT-Relation anwenden. Die Rechnung ist weiterhin **[S]**, bis diese Profile tatsächlich neu ausgewertet sind.

**Lokaler Datenbestand und öffentliche Archive:** Die Bestandsprüfung dieses Arbeitsverzeichnisses findet das Prüfskript und die daraus transkribierten SPARC-Komponenten, aber keine ursprünglichen stellar-photometrischen oder räumlichen H-I-Profile. Das ist ein **[B]**-Befund über den lokalen Bestand; folglich ist die vollständige Neuprojektion mit genau diesen lokalen Dateien nicht ausführbar. Die Behauptung, die vollständige Neuprojektion sei mit genau diesem lokalen Bestand bereits ausführbar, ist damit **[X]**. Dass SPARC öffentliche Photometrie- und Rotmod-Archive anbietet, ist **[B]**. Die Formatprüfung der offiziellen Rotmod-Tabelle zeigt Rad, $V_{obs}$, Fehler, $V_{gas}$, $V_{disk}$, $V_{bul}$, $SB_{disk}$ und $SB_{bul}$, aber kein rohes $\Sigma_{gas}(r)$; die SPARC-Datenseite beschreibt die Photometric Profiles als Flächenhelligkeiten der Sterne und die Rotmod-Produkte als berechnete baryonische Beiträge mit neigungskorrigierten stellaren Dichteprofilen. Damit enthalten die geprüften SPARC-Produkte kein direkt nutzbares unverarbeitetes radiales Gasdichteprofil **[B]**. Die Suche in der von SPARC zitierten Originalquelle Be87 (Begeman, Dissertation 1987) findet jedoch für NGC 3198 ein radiales H-I-Oberflächendichteprofil (Abb. 4.6) und eine ringweise Neigungskurve (Abb. 4.4). Das Gasprofil ist damit als veröffentlichte Abbildung verfügbar **[B]**, nicht als gefundene maschinenlesbare Tabelle; eine digitale Rekonstruktion aus den Abbildungen wäre ein eigener, mit Ableseunsicherheit zu versehender Arbeitsschritt. Begeman leitet die Dichte jedes Rings aus der mittleren beobachteten H-I-Säulendichte durch Multiplikation mit $\cos i(r)$ ab. Daher lautet die hier einschlägige Gasumrechnung $N_{HI,disk}(r)=N_{HI,obs}(r)\cos i(r)$; die für die Sternphotometrie beschriebene Korrektur $S_{disk}=S_{obs}/\cos i$ darf nicht auf das H-I-Profil übertragen werden. Die Aussage $S_{gas}=S_{gas,obs}/\cos i$ für diese H-I-Säulendichte ist **[X]** nach Begemans Definition. Ob eine Digitalisierung der Profile zusammen mit der verfügbaren Photometrie für eine konsistente neue Poisson-Rechnung genügt und welches Resultat folgt, bleibt **[S]**. Quellen: [Begeman (1987), Dissertation, NGC 3198 Kap. 4, Abb. 4.4–4.6](https://pure.rug.nl/ws/portalfiles/portal/3212065/c4.pdf), [SPARC-Tabelle 1 mit Quellenkürzeln](https://astroweb.case.edu/SPARC/SPARC_Lelli2016c.mrt), [SPARC-Datenseite](https://astroweb.case.edu/SPARC/), [offizielle Mass-Model-Tabelle](https://astroweb.case.edu/SPARC/MassModels_Lelli2016c.mrt).

**Ergänzung und Korrektur zum Umfang der Quellensuche:** Die unmittelbar folgende Prüfung von Begeman (1989) schließt die zuvor offene Frage, ob wenigstens eine zitierte Originalquelle eine numerische H-I-Dichtespur enthält: Tabelle 3 liefert $\Sigma_{HI}$ alle $0{,}5'$ von $0'$ bis $11{,}5'$, und Tabelle 2 liefert die dazugehörigen Ringneigungen alle $0{,}25'$ bis $11'$. Damit ist die frühere Aussage „in Be87 keine maschinenlesbare Tabelle gefunden“ weiterhin korrekt, aber sie beschreibt nicht mehr den vollständigen Quellensatz. Die kombinierte Be87/Be89-Datenbasis erlaubt ein radial gemitteltes Gasprofilmodell **[B]**. Am letzten Dichtepunkt $11{,}5'$ fehlt in Tabelle 2 eine entsprechende Neigung; für diesen einzelnen Punkt wird keine Neigung extrapoliert. Die Profile unterscheiden sich im äußeren Bereich zwischen Nord- und Südhälfte, und Tabelle 3 selbst enthält keine Fehler pro Radius; diese Unsicherheiten müssen in jeder Kurven-Likelihood ergänzt werden **[S]**. Für eine reine Neigungsverschiebung $\Delta i$ gegenüber Begemans jeweiliger Ringneigung folgt aus der Projektionsregel der Faktor $\cos(i+\Delta i)/\cos i$. Das Begleitprogramm berechnet diese Faktoren, nicht die anschließende Poisson-Rotationskurve. [Begeman (1989), Tabelle 2–3](https://sites.ualberta.ca/~pogosyan/teaching/ASTRO_322/WINTER_2008/Begeman1989A%2BA...223...47B.pdf).

**Erste berechnete Gas-Neigungssensitivität aus Be89:** Die Werte aus Be89 Tabelle 3 wurden in `ngc3198_begeman1989_hi.csv` transkribiert; die in Tabelle 2 fehlenden Neigungen auf den $0{,}5'$-Dichtradien wurden linear interpoliert. Für $R=11{,}5'$ wird keine Neigung angenommen und der Punkt bleibt bei der Reprojektion unberücksichtigt. Unter der reinen Geometrievariation $i_{neu}(R)=i_{Be89}(R)+\Delta i$ ergibt das Skript für $\Delta i=-3^\circ$ die lokalen Dichtefaktoren $1{,}146$ bis $1{,}225$, für $+3^\circ$ die Faktoren $0{,}772$ bis $0{,}851$. Eine Achsensymmetrie-Annahme und trapezförmige Integration $M_{HI}=2\pi\int R\Sigma_{HI}(R)\,dR$ bis $11'$ liefern bei Begemans Distanzmaßstab $1'=2{,}72$ kpc $M_{HI}=4{,}997\times10^9M_\odot$, in Übereinstimmung mit den in Tabelle 4 angegebenen $(5{,}0\pm0{,}2)\times10^9M_\odot$ **[B]** als Konsistenzcheck der Transkription und Integration. Bei unveränderter beobachteter Säulendichte verändert die reine $\mp3^\circ$-Neigungsverschiebung diesen integrierten Wert auf $5{,}807\times10^9M_\odot$ bzw. $4{,}174\times10^9M_\odot$. Dies sind geometrische Sensitivitätswerte, kein neu gefittetes Massenmodell. Der Quellartikel zeigt jenseits $7'$ eine Nord-Süd-Asymmetrie, und die Radialtabelle führt keine Fehlerbalken; deshalb sind die Massenabweichungen keine statistischen Konfidenzgrenzen. Noch offen **[S]** sind die Neuprojektion der Sternkomponenten, die Poisson-Berechnung beider baryonischer Komponenten und der Likelihoodvergleich über die vollständige Kurve. Berechnungsweg: `begeman1989_hi_neigungscheck.py`; HI-Daten und Ringneigungen: [Begeman (1989), Tabellen 2–4 und Abschnitt 6](https://sites.ualberta.ca/~pogosyan/teaching/ASTRO_322/WINTER_2008/Begeman1989A%2BA...223...47B.pdf).

#### Nachgerechnete NGC-3198-Profilprojektion und volle SPARC-Kurve

Die offene Rechenkette wurde als kontrolliertes Profilmodell weitergeführt. Das numerische H-I-Profil aus Begeman (1989), Tabelle 3, wurde mit den interpolierten Ringneigungen aus Tabelle 2 verschoben. Die H-I-Flächendichte wurde je Ring mit $\cos(i+\Delta i)/\cos i$ skaliert; Heliumfaktor 1,33 und SPARC-Distanz 13,8 Mpc wurden verwendet. Aus der so projizierten achsensymmetrischen, dünnen Gasscheibe wurde das Midplane-Potential mit dem elliptischen Integralkern berechnet und numerisch differenziert, also $V_g^2(R)=R\,\partial_R\Phi(R,0)$. Der Radiusbereich reicht über alle 43 SPARC-Kurvenpunkte. Am letzten H-I-Dichtepunkt ohne Ringneigung ($11{,}5'$) wurde keine Neigungsänderung angesetzt; das Profil wird bei $12'$ linear auf null getapert.

Als unabhängiger Einheiten- und Normierungscheck wird die bei 9,4 Mpc integrierte H-I-Masse $4{,}997\times10^9M_\odot$ bei gleicher Winkelprofilform mit $D^2$ auf 13,8 Mpc skaliert. Das ergibt $10{,}770\times10^9M_\odot$, gegenüber SPARCs Tabellenwert $10{,}869\times10^9M_\odot$ eine Abweichung von $-0{,}91\%$. Außerdem reproduziert die numerische Newton-Poisson-Rechnung den SPARC-Gasbeitrag an 28 Radien mit $|V_g|\ge5$ km/s mit RMS $1{,}04$ km/s. Diese Checks belegen die Konsistenz von Profiltranskription, Distanzskalierung und äußerer Gasgravitation **[B]**; sie validieren weder die Achsensymmetrie noch die fehlenden radialen Profilfehler.

Die Sternkomponente wurde für jede Änderung der gemeinsamen Neigung als einheitliche Oberflächendichtenormierung fortgeschrieben. Weil die Newton-Poisson-Gleichung linear in der Dichte ist, skaliert $V_*^2$ mit dieser Normierung; die Profilform bleibt in diesem vereinfachten Projektionsmodell fest. Für $V_{obs}$ wurden die gemessenen Sichtliniengeschwindigkeiten mit $\sin73^\circ/\sin(73^\circ+\Delta i)$ entprojiziert. Anschließend wurde für jeden der 43 Radien die in Dok. 308 festgelegte quadratische FFGFT-Beschleunigung $a=\sqrt{a_N^2+a_Na_0}$ mit $a_N=(V_g^2+\Upsilon_*V_*^2)/R$ und $\Upsilon_*=0{,}5$ angewandt. Die gemeinsame Neigung wurde im SPARC-Bereich $70^\circ$ bis $76^\circ$ mit Gauß-Prior $\sigma_i=3^\circ$ profiliert; als Datenbeitrag gingen nur die veröffentlichten zufälligen SPARC-Geschwindigkeitsfehler ein.

Eine Quellenambiguität betrifft die Sternkorrektur: Die SPARC-Rotationskurven-Anleitung schreibt $S_{face}=S_{obs}/\cos i$. Für eine auf projizierter Himmelsfläche gemessene, optisch dünne Scheibe folgt geometrisch jedoch $A_{sky}=A_{disk}\cos i$ und damit $S_{obs}=L/A_{sky}=S_{disk}/\cos i$, also $S_{face}=S_{obs}\cos i$. Eine Facharbeit beschreibt die Face-on-Korrektur des äußeren Scheibenlichts ausdrücklich als Multiplikation mit $\cos i$; für das Mid-IR setzt sie vernachlässigbare optische Tiefe an. Das stützt die geometrische Variante für den hier verwendeten 3,6-µm-Scheibenfall **[B]**. Die inverse Formel der SPARC-Anleitung widerspricht dieser Konvention, sofern $S_{obs}$ wie dort als beobachtete on-sky-Oberflächenhelligkeit verstanden wird. Ob die Anleitungsformel eine andere interne Definition von $S_{obs}$ verwendet oder ein Vorzeichen-/Schreibfehler ist, lässt sich aus den verfügbaren Angaben nicht entscheiden **[S]**. Beide Fälle bleiben deshalb im Rechenprotokoll; die geometrische Variante ist der physikalische Hauptfall, die wörtliche SPARC-Webformel der Sensitivitätszweig. Quellen: [SPARC-Rotationskurven-Anleitung](https://astroweb.case.edu/ssm/mond/mondprocedure.html), [SPARC-Datenbeschreibung](https://astroweb.cwru.edu/SPARC/), [Lelli, McGaugh & Schombert (2016), Abschnitte 3.2–3.3](https://iopscience.iop.org/article/10.3847/0004-6256/152/6/157), [Sofue (2018), Abschnitt 3.1](https://academic.oup.com/pasj/article/70/2/31/4969740).

| Sternkorrektur | M/L-Behandlung | Minimum im Bereich $70^\circ\le i\le76^\circ$ | $\chi^2_{data}$ | RMS-Residuum |
|---|---|---:|---:|---:|
| Geometrischer Hauptfall: $S_{face}=S_{obs}\cos i$ | fest $\Upsilon_*=0{,}5$ | $i=70{,}00^\circ$ (Rand) | 383,41 | 9,60 km/s |
| Wörtliche SPARC-Webformel: $S_{face}=S_{obs}/\cos i$ | fest $\Upsilon_*=0{,}5$ | $i=75{,}85^\circ$ | 175,35 | 8,82 km/s |
| Geometrischer Hauptfall | frei $0{,}1\le\Upsilon_*\le1$ | $i=76{,}00^\circ$ (Rand), $\Upsilon_*=0{,}715$ | 172,26 | 8,74 km/s |
| Wörtliche SPARC-Webformel | frei $0{,}1\le\Upsilon_*\le1$ | $i=76{,}00^\circ$ (Rand), $\Upsilon_*=0{,}490$ | 172,20 | 8,74 km/s |
| Geometrischer Hauptfall | Sensitivitätsfenster $0{,}4\le\Upsilon_*\le0{,}6$ | $i=72{,}75^\circ$, $\Upsilon_*=0{,}600$ (Rand) | 226,83 | 9,16 km/s |
| Wörtliche SPARC-Webformel | Sensitivitätsfenster $0{,}4\le\Upsilon_*\le0{,}6$ | $i=76{,}00^\circ$, $\Upsilon_*=0{,}490$ | 172,20 | 8,74 km/s |

Die zusätzlich freigegebene stellare M/L-Normierung erklärt den scheinbar großen Unterschied zwischen den beiden Korrekturen bei festem $\Upsilon_*=0{,}5$: In diesem Modell tritt die Normierung nur als Produkt $\Upsilon_*C(i)$ in $V_*^2$ auf. Mit $C_{\cos}(i)=\cos i/\cos73^\circ$ beziehungsweise $C_{1/\cos}(i)=1/C_{\cos}(i)$ kann derselbe stellare Beitrag bei festem $i$ durch
\[
\Upsilon_*^{(1/\cos)}=\Upsilon_*^{(\cos)} C_{\cos}(i)^2
\]
erzeugt werden. Bei $i=76^\circ$ ist $C_{\cos}=0{,}82745$: Die geometrische Projektion senkt die normierte Sternoberflächendichte; um den gefitteten effektiven Sternbeitrag zu erhalten, muss $\Upsilon_*$ auf $0{,}715$ steigen. Das Produkt bleibt $\Upsilon_*C=0{,}5916$. Der Vergleichszweig $\Upsilon_*^{(1/\cos)}=0{,}490$ liefert $0{,}5922$. Der Unterschied der Daten-$\chi^2$-Werte (172,26 gegen 172,20) ist kleiner als die Rasterauflösung der Suche. **Neue mathematische Erkenntnis [B]:** Bei einer reinen globalen Stern-Normierung sind die Photometriekonvention und ein freies konstantes $\Upsilon_*$ aus der Rotationskurve allein nahezu exakt entartet. Die schlechtere feste-$\Upsilon_*$-Passung ist daher kein Beleg dafür, dass die SPARC-Rohprofile bereits korrigiert wären.

**Interpretationsgrenze der Entartung:** Die Aussage „Normierungsartefakt“ gilt nur für den Vergleich der beiden parametrisierten Kurvenfits: die Rotationskurve misst hier nahezu nur $\Upsilon_*C(i)$. Sie bedeutet nicht, dass der intrinsische stellare M/L-Wert physikalisch beliebig oder ohne Bedeutung wäre. Wenn die geometrische Projektion $S_{face}=S_{obs}\cos i$ als physikalisch festgelegt gilt, ist $\Upsilon_*=0{,}715$ der bedingte Bestwert dieses Profilmodells. Ob dieser Wert durch die Sternpopulation gestützt wird, kann erst mit einem begründeten M/L-Wahrscheinlichkeitsmodell und dessen Unsicherheit beurteilt werden **[S]**. Die geometrische Aussage selbst und die Entartung des Kurvenfits sind davon getrennte Befunde **[B]**.

**Übertragbarkeit auf radiale Profiländerungen:** Die exakte M/L-Absorption gilt, wenn die Projektion die gesamte Sternoberflächendichte nur mit einem radial konstanten Faktor $C(i)$ ändert: $\Sigma_*(R;i)=C(i)\Sigma_{*,0}(R)$. Wegen der Linearität der Poisson-Gleichung ist dann $V_*^2(R;i)=C(i)V_{*,0}^2(R)$, und $\Upsilon_*$ kann $C(i)$ exakt kompensieren. Bei einer radial abhängigen Korrektur $C(R,i)$ ändert sich im Allgemeinen die Profilform; ein einziger konstanter M/L-Faktor kann diese Formänderung nicht absorbieren. **[B]** ist diese algebraische Unterscheidung; **[S]** bleibt, ob eine physikalisch konsistente Neuprojektion der tatsächlichen NGC-3198-Photometrie ein solches radiales $C(R,i)$ erzeugt und die Entartung im FFGFT-Fit aufhebt. Dafür braucht es ein unabhängig bestimmtes Rohprofil und ein festgelegtes Geometrie-/Dickenmodell; ein frei gewähltes $\Upsilon_*(R)$ wäre kein unabhängiger Test.

**Methodische Grenze eines freien radialen M/L-Profils:** Wird $\Upsilon_*(R)$ anhand derselben Rotationskurve frei angepasst, kann es bei gleicher Zielfunktion und einem erweiterten Modellraum die beste Residuenanpassung nicht verschlechtern; sie kann gleich bleiben oder besser werden **[B]**. Das liefert aber keine unabhängige Information darüber, ob das Profil durch die Sternpopulation oder durch die Neigungsprojektion physikalisch vorgegeben ist. Die enge Behauptung „ein solches Fitprofil ist ein unabhängiger Test der Sternpopulation/Projektion“ ist damit **[X]**; die Möglichkeit, dass ein unabhängig bestimmtes radiales M/L-Profil oder eine eigenständige Neuprojektion die Entartung aufhebt, bleibt **[S]**. Ein unabhängiger Test braucht externe Information, etwa ein begründetes M/L-Wahrscheinlichkeitsmodell oder Rohphotometrie samt festgelegtem Geometrie-/Dickenmodell. Mehr Modellfreiheit allein schließt die Informationslücke nicht.

Die SPARC-Datenseite kennzeichnet die herunterladbaren Photometric Profiles ausdrücklich als on-sky-Werte **ohne** Neigungskorrektur; damit ist die Behauptung, gerade diese Rohprofile seien bereits geneigt korrigiert, **[X]** im geprüften Quellenumfang. Die separaten Newtonschen Massmodelle enthalten dagegen bereits neigungskorrigierte Sternprofile. [SPARC-Datenbeschreibung](https://astroweb.cwru.edu/SPARC/). Für die geometrische Variante mit freiem $\Upsilon_*$ liegt der Fit bei $0{,}715$, oberhalb der im SPARC-Papier genannten SPS-Orientierung von etwa $0{,}4$–$0{,}6$. Dieses Intervall ist aber **keine harte Schranke**: Dasselbe Papier berichtet daneben deutlich niedrigere DiskMass-Ableitungen, etwa $\Upsilon_*\simeq0{,}14$–$0{,}20$ bei 3,6 µm, und diskutiert die Spannung zwischen den Verfahren. Daher ist das Intervall $0{,}4$–$0{,}6$ hier nur ein Sensitivitätsfenster, kein Ausschlusskriterium. Innerhalb dieses Fensters steigt $\chi^2_{data}$ für die geometrische Variante auf 226,83. Das ist ein bedingter Modellbefund **[B]**, kein formaler Ausschluss, da kein begründetes Wahrscheinlichkeitsprior für M/L und keine vollständige Systematik-/Kovarianzmatrix eingesetzt werden. [Lelli et al. (2016), Abschnitt 5.1](https://iopscience.iop.org/article/10.3847/0004-6256/152/6/157).

Auch nach freier gemeinsamer Anpassung bleibt das Vorzeichenwechselmuster in den drei Vergleichsradien bestehen: im geometrischen Hauptfall sind die Residuen bei $10{,}04$, $26{,}10$ und $44{,}08$ kpc $-5{,}76$, $+3{,}52$ und $+10{,}20$ km/s. Die beiden Sternkonventionen liefern für diese Punkte nahezu identische Werte, wie es die Normierungsentartung erwarten lässt. Die Kurvenanpassung ist weiterhin nur deskriptiv: SPARC-Fehler enthalten keine Neigungssystematik, Begemans Tabelle keine radialen Dichtefehler, und die Rechnung modelliert weder Nord-Süd-Asymmetrie noch H-I-Datenwürfel, Beam-Faltung oder vollständige Kovarianz. Kein formaler statistischer Ausschluss der FFGFT folgt daraus **[S]**.

**Aktualisierter Status:** Gasprofil, Projektion und Poisson-Neuberechnung über den SPARC-Radiusbereich **[B]**; geometrische Sternkorrektur $S_{face}=S_{obs}\cos i$ für optisch dünne on-sky-Helligkeit **[B]**; SPARC-Webformel gibt bei dieser Variablendefinition die Gegenrichtung an **[B]**, Ursache ihrer Formulierung **[S]**; die SPARC-Rohprofile seien bereits neigungskorrigiert **[X]** im geprüften Quellenumfang; freies $\Upsilon_*$ macht die beiden globalen Korrekturvarianten im Kurvenfit nahezu entartet **[B]**; vollständige Fehler-/Likelihoodanalyse und Datenwürfel-Neuanpassung **[S]**. Skript: `ngc3198_neigungsreprojektion.py`; Eingabedaten: `ngc3198_begeman1989_hi.csv`; Residuentabelle mit beiden Photometriekonventionen und drei M/L-Profilen, insgesamt $6\times43$ Zeilen: `ngc3198_neigungsreprojektion_ergebnisse.csv`.

## Einordnung gegenüber ΛCDM-Halo-Vorhersagen

Der Vergleich mit ΛCDM muss zwischen Simulationsergebnis, Einzelgalaxienfit und baryonischer Quelle unterscheiden. Das NFW-Profil ist eine empirische Näherung an die Halo-Dichteprofile aus kosmologischen N-Körper-Simulationen; die Simulationen liefern zusätzlich populationsstatistische Vorhersagen, etwa eine Mass-Konzentrations-Beziehung. Das ist eine weiter entwickelte Halo-Vorwärtsmodellierung, aber kein exakter erster-Prinzipien-Fit jedes einzelnen beobachteten Halos **[B, externe Literatur]**. [Navarro, Frenk & White (1997)](https://arxiv.org/abs/astro-ph/9611107).

Für die 175 SPARC-Galaxien verglichen Li et al. sieben Haloformen und marginalisierten unter anderem über stellare M/L, Distanz, Neigung, Konzentration und Halo-Masse. In dieser Analyse passten kernige Modelle im Allgemeinen besser als cuspy NFW; keine getestete Form reproduzierte die Mass-Konzentrations-Beziehung im Detail **[B, externe Literatur, für diese Analyse]**. Die neuere Zahlenangabe „Median 0,24 dex unter der Erwartung; 53 % mehr als 2σ“ stammt aus einer 2026er Preprint-Analyse. Sie ist als konkretes Resultat dieser Analyse zu führen, nicht als etablierter Konsens **[B für den Preprint-Befund; S für seine Verallgemeinerung/Konsensstatus]**. [Li et al. (2020)](https://doi.org/10.3847/1538-4365/ab700e) · [Da Silva (2026), Preprint](https://arxiv.org/abs/2610.05871).

Der Gaia-DR3-Vergleich von Beordo et al. bewertet MOND- und ΛCDM-Modelle als statistisch gleichwertig für die von ihnen ausgewählten jungen Scheibensterne bis etwa 19 kpc. Das ist ein Befund dieser Datenauswahl und Modellimplementierungen, kein allgemeiner Gleichwertigkeitsnachweis **[B, externe Literatur, begrenzt auf die Studie]**. [Beordo et al. (2024)](https://arxiv.org/abs/2407.12482).

Bei schwachen Linsen ist der Ausgang ebenfalls nicht abschließend: Mistele et al. leiteten aus gestapelten KiDS-Daten annähernd flache Geschwindigkeitsprofile bis zu sehr großen Radien ab; die Interpretation hängt unter anderem von Linsenauswahl, Isolation und dem verwendeten radialen Bereich ab. Eine Analyse von Meduri & Desai (2026) kommt für ihre vier baryonischen Massenbereiche zu dem Ergebnis, dass NFW- und Burkert-Profile die Linsendaten nicht überall beschreiben, während ein pseudo-isothermes Profil dies in allen vier Bereichen kann. Das belegt eine laufende Modell- und Methodendebatte, nicht die Widerlegung von ΛCDM **[B für die jeweiligen Studienergebnisse; S für den Gesamtausgang]**. [Mistele et al. (2024)](https://astroweb.case.edu/ssm/papers/Mistele_2024_ApJL_969_L3.pdf) · [Meduri & Desai (2026)](https://www.sciencedirect.com/science/article/pii/S221268642600244X).

Für den FFGFT-Vergleich gilt: Die hier dokumentierte NGC-3198-Rechnung hielt die radiale stellare Profilform fest und profilierte eine globale $\Upsilon_*$-Normierung sowie die Neigung; sie passte **kein** freies $\rho_*(r)$ an **[B, Methodenbefund]**. A142s $\rho(\mathbf x)$ ist die allgemeine Quelldichte der Feldgleichung und darf nicht ohne eigene Begründung mit der Sternendichte allein identifiziert werden. A142 bildet eine vorgegebene Quelle auf $m$ ab; eine FFGFT-interne Regel, die die für eine Galaxie einzusetzende Quelle aus Torusgrößen auswählt, wurde im geprüften Korpus nicht gefunden **[S]**. Der faire Unterschied lautet daher: ΛCDM besitzt simulationsgestützte statistische Vorhersagen für dunkle Halos; für die FFGFT-Quelle in A142 fehlt im geprüften Umfang eine entsprechende Auswahlregel. NFW allein legt seinerseits nicht das beobachtete baryonische Sternprofil fest; dieses benötigt photometrische Daten und Modelle der Galaxienbildung **[B, externe Literatur]**.
