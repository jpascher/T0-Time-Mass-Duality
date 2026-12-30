# Wartet, bis in stand.txt (im Arbeitsordner) "bereit" steht. So laesst sich das Bat schon starten, waehrend die neuen PDFs noch entstehen.
# Gibt es die Datei nicht, geht es sofort weiter.
param([string]$Ordner)
$ErrorActionPreference = 'Stop'
$stand = Join-Path $Ordner 'stand.txt'
function Wartet {
  if (-not (Test-Path -LiteralPath $stand)) { return $false }
  try { $z = Get-Content -LiteralPath $stand -TotalCount 1 -ErrorAction Stop } catch { return $true }
  return ("$z".Trim() -ne 'bereit')
}
if (-not (Wartet)) { exit 0 }
# Rechner und Bildschirm wach halten, sonst sperrt er sich vor dem Umwandeln
try { Add-Type -Name P -Namespace K -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);'; [void][K.P]::SetThreadExecutionState([uint32]2147483651) } catch { }
$t0 = Get-Date
Write-Host 'Die neuen PDFs sind noch nicht fertig. Sobald sie da sind, geht es von selbst weiter.' -ForegroundColor Cyan
Write-Host 'Bis dahin kann der Rechner normal benutzt werden. Er muss nur an und entsperrt bleiben.'
while (Wartet) {
  Write-Host ("`rWartet seit {0:N0} Minuten.   " -f ((Get-Date) - $t0).TotalMinutes) -NoNewline
  Start-Sleep -Seconds 15
}
Write-Host ''
Write-Host 'Die PDFs sind da. In einer Minute geht es los, dann bitte Maus und Tastatur nicht mehr benutzen.' -ForegroundColor Cyan
foreach ($i in 1..3) { try { [Console]::Beep(880, 400) } catch { }; Start-Sleep -Milliseconds 200 }
Start-Sleep -Seconds 60
exit 0
