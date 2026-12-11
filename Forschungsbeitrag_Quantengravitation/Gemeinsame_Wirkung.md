# Was eine gemeinsame FFGFT-Wirkung festlegen müsste

Eine gemeinsame **effektive** Wirkung lässt sich angeben. Ob sie eine **native** FFGFT-Wirkung ist, hängt daran, ob ihre Operatoren, Kopplungen und ihr Quantisierungsprinzip aus dem Träger bestimmt werden. Die Unterscheidung ist durch folgende Familie von Gegenmodellen prüfbar.

## Ein gemeinsames Variationsprinzip im schwachen Feld

**[SETZUNG]** Nach Wahl einer Zeitrichtung und im freien bzw. führenden schwachen Feld seien `χ` reelle Materiefluktuationen, `h` die beiden kanonisch normierten, transversal-spurlosen Tensoramplituden und `Φ` das mittelwertfreie Newton-Potential. Die Räume tragen periodische Randbedingungen. Setze in Einheiten ℏ=c=1 den positiven räumlichen Operator `A=−Δ` und definiere die reduzierte Wirkung

```text
S = ∫ dt [
      ½‖∂tχ‖² − ½⟨χ,(M² + A + a₆ A³)χ⟩
    + ½‖∂th‖² − ½⟨h,(A + b₆ A³)h⟩ + ⟨h,JTT⟩
    − ⟨Φ,ρ⟩ − ⟨Φ,AΦ⟩/(8πG)
    ].
```

`M²` ist eine nichtnegative innere Massenmatrix, `ρ` die reduzierte Materiedichte und `JTT` die transversal-spurlose Projektion des räumlichen Stresses mit der gewählten Tensorkopplung. Der lineare Quellterm setzt die übliche Schwachfeldkopplung an den Materiestress voraus. Die Koeffizienten `a₆,b₆≥0` haben Energiedimension −4. Das Modell gilt für die angegebenen physikalischen Freiheitsgrade und den Newtonschen Zwang. Für eine volle kovariante Wirkung fehlen insbesondere die weiteren metrischen Zwangsgleichungen und ihre nichtlineare Dynamik.

**[B]** Die Variation und die freie ebene Mode ergeben unmittelbar

| Sektor | Gleichung oder Dispersionsrelation |
|---|---|
| Materie | `ωχ²=mᵢ²+k²+a₆k⁶` bei `M²vᵢ=mᵢ²vᵢ` |
| Tensor | `∂t²h+(A+b₆A³)h=JTT`, im Vakuum `ωh²=k²+b₆k⁶` |
| Newton-Potential | `ΔΦ=4πG(ρ−⟨ρ⟩)` |

Die Quelle ist die Variation des Materieterms nach `Φ`. Eliminieren von `Φ` gibt den Hamiltonterm `½⟨ρ,Wρ⟩` mit `W=4πGΔ⁻¹(1−P₀)`. Wird die Materie kanonisch quantisiert und die regulierte Dichte als Operator eingesetzt, entsteht daraus für zwei unterscheidbare Körper der Newtonsche Paarterm. Wird die Dichte vor dem Quadrieren durch ihren Erwartungswert ersetzt, entsteht eine andere Dynamik. Ein gemeinsames **klassisches** Variationsprinzip entscheidet diese beiden Vorschriften allein noch nicht.

Für einen positiven Koeffizienten `a₆` oder `b₆` hat der entsprechende freie euklidische Operator im Kontinuums-UV `d_s=1+3/3=2`. Der Übergang beginnt größenordnungsmäßig bei `k=a₆⁻¹/⁴` bzw. `k=b₆⁻¹/⁴`. Ein unabhängiger Tensorfreiheitsgrad und räumliche Terme sechster Ordnung sind bekannte mögliche Zusatzbausteine. Eine Renormierungsaussage setzt die tatsächlichen Wechselwirkungsvertizes voraus.

## Warum die bisher verwendeten Bedingungen die Wirkung nicht auswählen

**[B]** Im freien Modell bleiben periodische Randbedingungen, die kompatiblen Isometrien und der Kleinimpulsgrenzfall erhalten, wenn man `A³` durch einen höheren positiven Polynomterm ersetzt oder `a₆` und `b₆` unabhängig variiert. Der Beweis ist unmittelbar auf den Fouriermoden. Jede Isometrie kommutiert mit `A` und damit mit seinen Polynomen. Terme sechster und höherer Ordnung lassen den Koeffizienten von `k²` unverändert. `T=H⁻¹` kann auf dem positiven Spektralraum für jeden dieser Hamiltonoperatoren definiert werden, sodass `TH=1` alle Varianten erfüllt. Innere Massenmatrizen, die mit der Trägerdarstellung kommutieren, sind ebenfalls mit diesen Bedingungen vereinbar. Ihre Eigenwerte folgen daraus nicht.

Ein konkretes Paar ist die freie Dispersion `ω²=k²+(k⁶/M⁴)` bzw. `ω²=k²+(k⁸/M⁶)`. Beide haben denselben glatten IR-Koeffizienten, dieselben Torusmoden und auf dem positiven Spektralraum dieselbe formale Reziprozität. Im UV ergeben sie die verschiedenen spektralen Dimensionen `2` und `7/4`. Damit kann der geprüfte gemeinsame Kern den UV-Exponenten nicht eindeutig auswählen. Der Befund gilt für den angegebenen Kern der Annahmen. Ein zusätzliches FFGFT-Prinzip könnte die Gegenmodelle ausschließen.

## Ein präziser gemeinsamer Test

**[S]** Wenn die Behauptung lautet, dass beide Sektoren nach kanonischer Normierung vom *gleichen* räumlichen Operator kommen, ist `M²` ein sektoraler tiefer Anteil und die führende Korrektur muss im Modell `a₆=b₆` erfüllen. Das liefert bei gleichem physikalischem Impuls

```text
(ωχ² − mᵢ² − k²)/k⁶ = (ωh² − k²)/k⁶    für k ≠ 0.
```

Diese Gleichheit ist an einem konkret vorgeschlagenen Trägeroperator ausrechenbar. Gleiche UV-Exponenten genügen dafür nicht. Auch eine Übereinstimmung der beiden Koeffizienten würde die Massenmatrix und die Dichtekopplung noch nicht bestimmen. Eine native Lösung müsste daher aus einem angegebenen Grundoperator seine Materie- und Tensorblöcke, seine Variation nach dem Potential bzw. der Metrik und den Quantisierungsschritt gemeinsam liefern. Der Test macht prüfbar, ob dieser Schritt tatsächlich gelungen ist.

## Bezug zur Literatur

- P. Hořava, anisotrope Gravitation und spektrale Dimension. [Dynamik](https://arxiv.org/abs/0901.3775) und [Wärmekernskalierung](https://arxiv.org/abs/0902.3657).
- S. Bose et al., gravitationsinduzierte Verschränkung als Test einer kohärenten Kopplung. [Materiewellenmodell](https://arxiv.org/abs/1707.06050).
