# Wandelt alle PDFs dieses Ordners (mit Unterordnern) der Reihe nach in Kindle Create in KPF um.
# Laeuft Kindle Create nicht, wird es gestartet. Laeuft es, muss die Startseite oder ein gespeichertes Projekt zu sehen sein.
# Abbruch: Esc gedrueckt halten. Fertige Buecher (KPF vorhanden und neuer als das PDF) werden uebersprungen.
# Rueckgabe: 0 = alles erledigt, 1 = angehalten, 2 = mit Esc abgebrochen.
param([int]$Anzahl = 0, [string]$Ordner = '')
$ErrorActionPreference = 'Stop'
if (-not $Ordner) { $Ordner = Split-Path -Parent $MyInvocation.MyCommand.Path }
$Ordner = (Resolve-Path -LiteralPath $Ordner).Path
$Log = Join-Path $Ordner 'umwandeln_log.txt'
Add-Type -AssemblyName WindowsBase, UIAutomationClient, UIAutomationTypes, System.Windows.Forms, System.Drawing
Add-Type @'
using System; using System.Collections.Generic; using System.Runtime.InteropServices;
public static class W {
  public delegate bool P(IntPtr h, IntPtr l);
  [StructLayout(LayoutKind.Sequential)] public struct PT { public int X; public int Y; }
  [DllImport("user32.dll")] static extern bool EnumWindows(P p, IntPtr l);
  [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] static extern bool BringWindowToTop(IntPtr h);
  [DllImport("user32.dll")] static extern bool ShowWindow(IntPtr h, int n);
  [DllImport("user32.dll")] static extern bool AttachThreadInput(uint a, uint b, bool f);
  [DllImport("kernel32.dll")] static extern uint GetCurrentThreadId();
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int x, int y);
  [DllImport("user32.dll")] static extern void mouse_event(uint f, uint x, uint y, uint d, UIntPtr e);
  [DllImport("user32.dll")] static extern IntPtr WindowFromPoint(PT p);
  [DllImport("user32.dll")] static extern short GetAsyncKeyState(int k);
  public static List<IntPtr> Fenster(uint pid) { var r = new List<IntPtr>(); EnumWindows((h, l) => { uint q; GetWindowThreadProcessId(h, out q); if (q == pid && IsWindowVisible(h)) r.Add(h); return true; }, IntPtr.Zero); return r; }
  public static bool Vorne(IntPtr h) { if (IsIconic(h)) ShowWindow(h, 9); uint x; uint a = GetWindowThreadProcessId(GetForegroundWindow(), out x), b = GetCurrentThreadId(); if (a != b) AttachThreadInput(b, a, true); BringWindowToTop(h); SetForegroundWindow(h); if (a != b) AttachThreadInput(b, a, false); return GetForegroundWindow() == h; }
  public static uint PidAn(int x, int y) { PT p; p.X = x; p.Y = y; uint q; GetWindowThreadProcessId(WindowFromPoint(p), out q); return q; }
  public static void Klick() { mouse_event(2, 0, 0, 0, UIntPtr.Zero); System.Threading.Thread.Sleep(60); mouse_event(4, 0, 0, 0, UIntPtr.Zero); }
  public static bool Esc() { return (GetAsyncKeyState(27) & 0x8000) != 0; }
  [DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);
}
'@
[void][W]::SetProcessDPIAware()
$AE = [System.Windows.Automation.AutomationElement]
$Unter = [System.Windows.Automation.TreeScope]::Descendants

function Sag($t) { $z = (Get-Date -Format 'HH:mm:ss') + '  ' + $t; Write-Host $z; Add-Content -Path $Log -Value $z -Encoding UTF8 }
function Pruef-Esc { if ([W]::Esc()) { throw 'Abbruch mit Esc' } }
function Warte([double]$s) { $e = (Get-Date).AddSeconds($s); while ((Get-Date) -lt $e) { Pruef-Esc; Start-Sleep -Milliseconds 100 } }

# Offenes Fenster von Kindle Create mit dieser Kennung (und, falls angegeben, passendem Titel)
function Fenster($Id, $Titel) {
  foreach ($h in [W]::Fenster([uint32]$script:Kpid)) {
    try { $f = $AE::FromHandle($h); if ($f.Current.AutomationId -eq $Id -and (-not $Titel -or $f.Current.Name -like $Titel)) { return $f } } catch { }
  }
  return $null
}
function Warte-Fenster($Id, $Titel, [int]$Sek, $Was) {
  $e = (Get-Date).AddSeconds($Sek)
  while ((Get-Date) -lt $e) { Pruef-Esc; $f = Fenster $Id $Titel; if ($f) { Warte 0.5; return $f }; Start-Sleep -Milliseconds 300 }
  throw "Fenster nicht gekommen: $Was"
}
function Warte-Weg($Id, $Titel, [int]$Sek) {
  $e = (Get-Date).AddSeconds($Sek)
  while ((Get-Date) -lt $e) { Pruef-Esc; if (-not (Fenster $Id $Titel)) { return $true }; Start-Sleep -Milliseconds 200 }
  return $false
}
function Nach-Vorne($f) {
  $h = [IntPtr]$f.Current.NativeWindowHandle
  for ($i = 0; $i -lt 10; $i++) { if ([W]::Vorne($h)) { Start-Sleep -Milliseconds 200; return }; Start-Sleep -Milliseconds 300 }
  throw 'Kindle Create kommt nicht nach vorne'
}
function Finde($f, $Eigenschaft, $Wert) {
  return $f.FindFirst($Unter, (New-Object System.Windows.Automation.PropertyCondition($Eigenschaft, $Wert)))
}
function Knopf($f, [string[]]$Namen) {
  $c = New-Object System.Windows.Automation.PropertyCondition($AE::ControlTypeProperty, [System.Windows.Automation.ControlType]::Button)
  foreach ($k in $f.FindAll($Unter, $c)) { if ($Namen -contains $k.Current.Name.Replace('&', '')) { return $k } }
  return $null
}
# Klickt nur, wenn an der Stelle wirklich Kindle Create liegt
function Klick-Punkt($f, [int]$x, [int]$y) {
  Pruef-Esc; Nach-Vorne $f
  if ([W]::PidAn($x, $y) -ne $script:Kpid) { throw "An der Klickstelle ($x, $y) liegt ein anderes Programm" }
  [void][W]::SetCursorPos($x, $y); Start-Sleep -Milliseconds 120; [W]::Klick(); Start-Sleep -Milliseconds 300
}
function Klick($f, $k, $Was, [double]$rx = 0.5, [double]$ry = 0.5) {
  if (-not $k) { throw "Nicht gefunden: $Was" }
  $e = (Get-Date).AddSeconds(30); while (-not $k.Current.IsEnabled -and (Get-Date) -lt $e) { Warte 0.3 }
  $r = $k.Current.BoundingRectangle
  if ($r.IsEmpty -or $r.Width -lt 2) { throw "Nicht sichtbar: $Was" }
  Klick-Punkt $f ([int]($r.X + $r.Width * $rx)) ([int]($r.Y + $r.Height * $ry))
}
# Welche Seite zeigt das Startfenster? Erkannt an der Farbe der Knoepfe unten (Fenster 1028 x 647).
# Die Angaben von Kindle Create selbst taugen dafuer nicht, es meldet auch verdeckte Knoepfe als sichtbar.
function Seite($f) {
  Nach-Vorne $f; $r = $f.Current.BoundingRectangle
  [void][W]::SetCursorPos([int]($r.X + $r.Width * 0.5), [int]($r.Y + $r.Height * 0.08)); Warte 0.4
  $b = New-Object System.Drawing.Bitmap([int]$r.Width), ([int]$r.Height)
  $g = [System.Drawing.Graphics]::FromImage($b); $g.CopyFromScreen([int]$r.X, [int]$r.Y, 0, 0, $b.Size)
  $t = @{}
  foreach ($x in 735, 800, 940) { $c = $b.GetPixel([int]($r.Width * $x / 1028), [int]($r.Height * 606 / 647)); $t[$x] = ($c.R -lt 90 -and $c.G -gt ($c.R + 40) -and $c.B -gt ($c.R + 50) -and $c.G -lt 175) }
  $c = $b.GetPixel(3, [int]($r.Height * 545 / 647)); $replica = ($c.B -gt 150 -and $c.R -lt 100)
  $g.Dispose(); $b.Dispose()
  if ($t[735] -and $t[800]) { if ($replica) { return 'Datei' } else { return 'Auswahl' } }
  if ($t[800]) { if ($replica) { return 'Replica' } else { return 'Auswahl' } }
  if ($t[940]) { return 'Start' }
  return 'unbekannt'
}
# Klick an eine Stelle des Startfensters, gemessen im Bild 1028 x 647
function Klick-Start($f, [double]$x, [double]$y) { $r = $f.Current.BoundingRectangle; Klick-Punkt $f ([int]($r.X + $r.Width * $x / 1028)) ([int]($r.Y + $r.Height * $y / 647)) }
function Taste($f, $t) {
  Pruef-Esc; Nach-Vorne $f
  $q = [uint32]0; [void][W]::GetWindowThreadProcessId([W]::GetForegroundWindow(), [ref]$q)
  if ($q -ne $script:Kpid) { throw 'Ein anderes Programm ist vorne' }
  [System.Windows.Forms.SendKeys]::SendWait($t); Start-Sleep -Milliseconds 300
}
# Traegt den ganzen Pfad in das Feld "Dateiname" ein und bestaetigt
function Datei-Dialog($d, $Pfad, [string[]]$Knoepfe) {
  $titel = $d.Current.Name
  $feld = Finde $d $AE::AutomationIdProperty 'QFileDialog.fileNameEdit'
  if ($feld) { Klick $d $feld 'Feld Dateiname' }
  [System.Windows.Forms.Clipboard]::SetText($Pfad)
  Taste $d '^a'; Taste $d '^v'; Warte 0.5
  if ($feld) { try { $v = $feld.GetCurrentPattern([System.Windows.Automation.ValuePattern]::Pattern).Current.Value } catch { $v = $Pfad }
    if ($v -ne $Pfad) { throw "Im Feld Dateiname steht: $v" } }
  Taste $d '{ENTER}'
  if (-not (Warte-Weg 'QFileDialog' $titel 3)) { Klick $d (Knopf $d $Knoepfe) $Knoepfe[0]; if (-not (Warte-Weg 'QFileDialog' $titel 8)) { throw "Dateifenster schliesst nicht: $titel" } }
}
function Texte($f) { $o = @(); foreach ($e in $f.FindAll($Unter, [System.Windows.Automation.Condition]::TrueCondition)) { if ($e.Current.Name) { $o += $e.Current.Name } }; return ($o -join ' | ') }

function Buch($pdf, $kpf) {
  $haupt = Fenster 'QtMainWindow' $null; $start = Fenster 'QtWelcomeScreen' $null
  if (-not $start) {
    if (-not $haupt) { throw 'Kindle Create zeigt weder die Startseite noch ein Projekt' }
    Taste $haupt '^n'
    $start = Warte-Fenster 'QtWelcomeScreen' $null 30 'Neues Projekt'
  }
  $weg = @()
  for ($n = 0; $true; $n++) {
    $s = Seite $start; $weg += $s
    if ($s -eq 'Datei') { break }
    if ($n -ge 12) { throw ('Seite "Datei auswaehlen" nicht erreicht: ' + ($weg -join ', ')) }
    switch ($s) {
      'Start'   {                                # Neu erstellen markieren, dann "Waehlen Sie"; hilft das nicht, Doppelklick
        Klick-Start $start 733 79; Warte 0.6
        if ((Seite $start) -eq 'Start') { if ($n % 2 -eq 0) { Klick-Start $start 973 616 } else { Klick-Start $start 733 79; [W]::Klick() } }
      }
      'Auswahl' { Klick-Start $start 48 540 }    # Print Replica
      'Replica' { Klick-Start $start 886 616 }   # Fortfahren
    }
    Warte 0.8
    $x = Fenster 'QtWelcomeScreen' $null; if ($x) { $start = $x }
  }
  Klick-Start $start 866 616                     # Datei auswaehlen (.pdf)
  Datei-Dialog (Warte-Fenster 'QFileDialog' 'Aus Datei*' 20 'Aus Datei importieren') $pdf @('Öffnen', 'Open')

  # Einlesen: auf die Meldung zu den Lesezeichen warten (kann fehlen), dann auf das Projektfenster
  $e = (Get-Date).AddSeconds(300); $ruhig = 0
  while ($true) {
    if ((Get-Date) -gt $e) { throw 'Einlesen dauert laenger als 5 Minuten' }
    $m = Fenster 'QtMessageBox' $null
    if ($m) {
      $t = Texte $m
      if ($t -notmatch 'Lesezeichen|bookmark') { throw "Unerwartete Meldung: $t" }
      Klick $m (Knopf $m @('OK')) 'OK'; $ruhig = 0; Warte 1; continue
    }
    if (-not (Fenster 'QtWelcomeScreen' $null) -and (Fenster 'QtMainWindow' $null)) { $ruhig++ } else { $ruhig = 0 }
    if ($ruhig -ge 6) { break }
    Warte 0.5
  }
  $haupt = Fenster 'QtMainWindow' $null
  Klick $haupt (Knopf $haupt @('Exportieren', 'Export')) 'Exportieren'
  Datei-Dialog (Warte-Fenster 'QFileDialog' 'Datei zur*' 120 'Datei zur Veroeffentlichung speichern') $kpf @('Speichern', 'Save')
  $e = (Get-Date).AddSeconds(600)
  while (-not ($n = Fenster 'NotificationTemplateDialog' $null)) {
    $m = Fenster 'QtMessageBox' $null; if ($m) { throw ('Unerwartete Meldung: ' + (Texte $m)) }
    if ((Get-Date) -gt $e) { throw 'Export dauert laenger als 10 Minuten' }
    Warte 0.5
  }
  Warte 0.5
  Klick $n (Finde $n $AE::AutomationIdProperty 'NotificationTemplateDialog.frame.cancelButton') 'OK'
  [void](Warte-Weg 'NotificationTemplateDialog' $null 10)
  if (-not (Test-Path -LiteralPath $kpf) -or (Get-Item -LiteralPath $kpf).Length -lt 50000) { throw 'KPF fehlt oder ist zu klein' }
}

$alle = Get-ChildItem -LiteralPath $Ordner -Recurse -Filter *.pdf | Where-Object { $_.FullName -notmatch '_KC\\' } | Sort-Object FullName
$offen = @($alle | Where-Object { $k = [IO.Path]::ChangeExtension($_.FullName, '.kpf'); -not (Test-Path -LiteralPath $k) -or (Get-Item -LiteralPath $k).LastWriteTime -lt $_.LastWriteTime })
Sag "$($alle.Count) PDFs, davon $($offen.Count) noch offen"
if ($offen.Count -eq 0) { exit 0 }
if ($Anzahl -gt 0) { $offen = @($offen | Select-Object -First $Anzahl) }

# Kindle Create suchen, sonst starten
function Kindle { Get-Process | Where-Object { $_.ProcessName -eq 'Kindle Create' -and $_.MainWindowHandle -ne 0 } | Select-Object -First 1 }
$proz = Kindle
if (-not $proz) {
  $exe = Join-Path $env:LOCALAPPDATA 'Amazon\Kindle Create\Kindle Create.exe'
  if (-not (Test-Path -LiteralPath $exe)) { Sag "Kindle Create nicht gefunden: $exe"; exit 1 }
  Sag 'Kindle Create wird gestartet'; Start-Process -FilePath $exe
  $e = (Get-Date).AddSeconds(180)
  while (-not $proz -and (Get-Date) -lt $e) { Start-Sleep -Seconds 1; $proz = Kindle }
  if (-not $proz) { Sag 'Kindle Create ist nach drei Minuten nicht da'; exit 1 }
}
$script:Kpid = [uint32]$proz.Id
Write-Host 'Start in 5 Sekunden. Bitte Maus und Tastatur nicht benutzen. Abbruch: Esc gedrueckt halten.' -ForegroundColor Cyan
$i = 0
[void][W]::SetThreadExecutionState([uint32]2147483651)   # Bildschirm bleibt an, solange das Skript laeuft
try {
  Warte 5
  $e = (Get-Date).AddSeconds(120)
  while (-not (Fenster 'QtWelcomeScreen' $null) -and -not (Fenster 'QtMainWindow' $null)) { if ((Get-Date) -gt $e) { throw 'Kindle Create zeigt weder die Startseite noch ein Projekt' }; Warte 0.5 }
  foreach ($d in $offen) {
    $i++; $t0 = Get-Date; Sag "[$i/$($offen.Count)] $($d.Name)"
    # Reste einer frueheren Umwandlung im Arbeitsordner entfernen, sonst fragt Kindle Create nach dem Ueberschreiben
    $k = [IO.Path]::ChangeExtension($d.FullName, '.kpf'); $alt = $d.FullName.Substring(0, $d.FullName.Length - 4) + '_KC'
    foreach ($w in $k, $alt) { if (Test-Path -LiteralPath $w) { try { Remove-Item -LiteralPath $w -Recurse -Force } catch { throw "Laesst sich nicht ersetzen, vielleicht noch in Kindle Create offen: $w" } } }
    Buch $d.FullName $k
    Sag ('     fertig in {0:N0} s' -f ((Get-Date) - $t0).TotalSeconds); Warte 1
  }
  Sag "Alles erledigt: $i"
} catch {
  $code = 1; if ($_.Exception.Message -eq 'Abbruch mit Esc') { $code = 2 }
  Sag "ANGEHALTEN: $($_.Exception.Message)  (Zeile $($_.InvocationInfo.ScriptLineNumber))"
  try {
    $h = [W]::GetForegroundWindow(); $q = [uint32]0; [void][W]::GetWindowThreadProcessId($h, [ref]$q)
    if ($q -eq $script:Kpid) {
      $r = $AE::FromHandle($h).Current.BoundingRectangle; $b = New-Object System.Drawing.Bitmap([int]$r.Width), ([int]$r.Height)
      $g = [System.Drawing.Graphics]::FromImage($b); $g.CopyFromScreen([int]$r.X, [int]$r.Y, 0, 0, $b.Size); $b.Save((Join-Path $Ordner 'umwandeln_fehler.png')); Sag 'Bild gespeichert: umwandeln_fehler.png'
    }
  } catch { }
  exit $code
}
