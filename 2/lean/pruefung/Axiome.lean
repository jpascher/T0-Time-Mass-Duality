/-
Axiomprüfung für alle Sätze eines Lean-Pakets im FFGFT-Korpus.

Aufruf aus dem Paketverzeichnis, nach `lake build`:
  lake env lean --run ../pruefung/Axiome.lean FfgftPilot [Datei]

Mit [Datei] werden die Namen aller Sätze dorthin geschrieben.

Geprüft wird jeder Satz aus den Modulen, deren Name mit dem angegebenen
Paketnamen beginnt:
 1. Es gibt dort kein eigenes Axiom.
 2. Jeder Satz stützt sich, auch mittelbar, nur auf die drei Standardaxiome
    propext, Classical.choice und Quot.sound. `sorryAx`, `Lean.ofReduceBool`
    und `Lean.trustCompiler` führen zum Abbruch.
-/
import Lean
open Lean

def erlaubt : List Name := [``propext, ``Classical.choice, ``Quot.sound]

def main (args : List String) : IO UInt32 := do
  let paket :: rest := args | do IO.eprintln "Aufruf: lake env lean --run Axiome.lean <Paket> [Datei]"; return 2
  let wurzel := paket.toName
  initSearchPath (← findSysroot)
  let env ← importModules #[{ module := wurzel }] {}
  let mut saetze := 0
  let mut ohne := 0
  let mut module := 0
  let mut je : Std.HashMap Name Nat := {}
  let mut fehler := 0
  let mut namen : Array String := #[]
  for m in env.header.moduleNames, d in env.header.moduleData do
    unless wurzel.isPrefixOf m do continue
    module := module + 1
    for c in d.constants do
      -- Der Übersetzer legt als `unsafe` markierte Platzhalter an (`_spec_…`);
      -- kein Satz kann sie benutzen, sie zählen deshalb nicht als Axiom.
      if let .axiomInfo x := c then
        unless x.isUnsafe do
          IO.eprintln s!"Eigenes Axiom in {m}: {c.name}"; fehler := fehler + 1
      -- Sätze sind geprüft samt allen Definitionen, die sie benutzen;
      -- Zwischenprodukte des Übersetzers (`_cstage`) gehören zu keinem Beweis.
      unless c matches .thmInfo _ do continue
      let (_, s) := ((CollectAxioms.collect c.name).run env).run {}
      for a in s.axioms do
        unless erlaubt.contains a do
          IO.eprintln s!"{m}: {c.name} benutzt {a}"; fehler := fehler + 1
      unless c.name.isInternalDetail do
        saetze := saetze + 1
        namen := namen.push (c.name.toString (escape := false))
        if s.axioms.isEmpty then ohne := ohne + 1
        for a in s.axioms do je := je.insert a (je.getD a 0 + 1)
  IO.println s!"{paket}: {module} Module, {saetze} Sätze, davon {ohne} ganz ohne Axiom"
  for a in erlaubt do IO.println s!"  {a}: {je.getD a 0} Sätze"
  if saetze == 0 then IO.eprintln "Keine Sätze gefunden"; return 1
  if fehler > 0 then IO.eprintln s!"FEHLER: {fehler}"; return 1
  if let datei :: _ := rest then IO.FS.writeFile datei ("\n".intercalate namen.toList ++ "\n")
  IO.println "In Ordnung: nur Standardaxiome"
  return 0
