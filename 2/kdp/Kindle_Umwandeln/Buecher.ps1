# holen:   kopiert neue oder geaenderte eBook-PDFs aus dem Repo in den Arbeitsordner
# ablegen: prueft die fertigen KPF-Dateien und legt sie im Repo neben die PDFs
# Welche Buecher das sind, steht in buecher.csv (Spalten: pdf;ordner;kpf_ablage, mehrere Ablagen mit | getrennt).
param([ValidateSet('holen', 'ablegen')][string]$Schritt, [string]$Ordner)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.IO.Compression, System.IO.Compression.FileSystem
$hier = Split-Path -Parent $MyInvocation.MyCommand.Path
$Repo = (Resolve-Path -LiteralPath (Join-Path $hier '../../..')).Path
$liste = Import-Csv -LiteralPath (Join-Path $hier 'buecher.csv') -Delimiter ';'
function Summe($p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash }
# Steckt genau dieses PDF in der KPF-Datei (ein Zip)?
function Passt($kpf, $pdf) {
  $laenge = (Get-Item -LiteralPath $pdf).Length; $soll = Summe $pdf; $z = $null
  try {
    $z = [IO.Compression.ZipFile]::OpenRead($kpf)
    foreach ($e in $z.Entries) {
      if ($e.Length -ne $laenge) { continue }
      $sha = [Security.Cryptography.SHA256]::Create(); $st = $e.Open()
      try { $ist = [BitConverter]::ToString($sha.ComputeHash($st)).Replace('-', '') } finally { $st.Dispose(); $sha.Dispose() }
      if ($ist -eq $soll) { return $true }
    }
  } catch { return $false } finally { if ($z) { $z.Dispose() } }
  return $false
}
$n = 0; $offen = 0; $fehlt = 0
foreach ($b in $liste) {
  $quelle = Join-Path $Repo $b.pdf; $ziel = Join-Path (Join-Path $Ordner $b.ordner) (Split-Path -Leaf $b.pdf); $name = Split-Path -Leaf $b.pdf
  if (-not (Test-Path -LiteralPath $quelle)) { Write-Host "FEHLT im Repo: $($b.pdf)" -ForegroundColor Yellow; $fehlt++; continue }
  $kpf = [IO.Path]::ChangeExtension($ziel, '.kpf')
  if ($Schritt -eq 'holen') {
    # schon umgewandelt? Dann liegt im Repo eine KPF mit genau diesem PDF
    $da = Join-Path (Join-Path $Repo ($b.kpf_ablage.Split('|')[0])) ([IO.Path]::ChangeExtension($name, '.kpf'))
    if ((Test-Path -LiteralPath $da) -and (Passt $da $quelle)) { continue }
    if ((Test-Path -LiteralPath $ziel) -and (Summe $ziel) -eq (Summe $quelle)) { $n++; continue }
    [void](New-Item -ItemType Directory -Force -Path (Split-Path -Parent $ziel))
    Copy-Item -LiteralPath $quelle -Destination $ziel -Force; (Get-Item -LiteralPath $ziel).LastWriteTime = Get-Date
    Write-Host "geholt: $name"; $n++
  } else {
    if (-not (Test-Path -LiteralPath $kpf)) { continue }
    if (-not (Passt $kpf $quelle)) { Write-Host "NICHT abgelegt, KPF passt nicht zum PDF im Repo: $name" -ForegroundColor Yellow; $offen++; continue }
    foreach ($a in $b.kpf_ablage.Split('|')) { Copy-Item -LiteralPath $kpf -Destination (Join-Path $Repo $a) -Force }
    $n++
  }
}
if ($Schritt -eq 'holen') { Write-Host "$n Buecher sind umzuwandeln, alle anderen sind aktuell. Ordner: $Ordner" -ForegroundColor Cyan }
else { Write-Host "$n KPF-Dateien im Repo abgelegt, $offen nicht passend. Jetzt pushen." -ForegroundColor Cyan }
if ($fehlt) { exit 1 }
