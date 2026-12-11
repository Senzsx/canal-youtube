# Genera muestras cortas con varias voces masculinas para comparar
# Uso:
#   cd C:\Users\jsotob\Desktop\Canal\videos\video-01
#   powershell -ExecutionPolicy Bypass -File .\probar_voces.ps1

$ErrorActionPreference = "Stop"

# Detectar Python real (evitar alias stub de WindowsApps)
$py = $null
foreach ($c in @("py", "python", "python3")) {
  $cmd = Get-Command $c -ErrorAction SilentlyContinue
  if ($cmd -and $cmd.Source -notlike "*\WindowsApps\*") { $py = $cmd.Source; break }
}
if (-not $py) {
  foreach ($c in @("python", "python3", "py")) {
    $cmd = Get-Command $c -ErrorAction SilentlyContinue
    if (-not $cmd) { continue }
    try { & $cmd.Source --version *> $null; if ($LASTEXITCODE -eq 0) { $py = $cmd.Source; break } } catch {}
  }
}
if (-not $py) {
  throw "No se encontro Python real instalado. Instala con: winget install Python.Python.3.12 --accept-source-agreements --accept-package-agreements (luego cierra y abre PowerShell)."
}

& $py -m pip install --upgrade edge-tts | Out-Null

$rate = "+10%"
$pitch = "+1Hz"
$text = "Imagina esto. Es de madrugada. Estás solo frente a una pantalla. De pronto suena una alarma roja y el sistema te muestra algo imposible de ignorar: misiles nucleares vienen en camino. Tienes unos minutos para decidir. ¿Qué harías?"

$voices = @(
  "es-US-AlonsoNeural",
  "es-MX-JorgeNeural",
  "es-AR-TomasNeural",
  "es-ES-AlvaroNeural",
  "es-CO-GonzaloNeural"
)

foreach ($v in $voices) {
  $out = ".\prueba-$($v.Replace('es-','').Replace('Neural','').ToLower()).mp3"
  Write-Host "Generando $v -> $out"
  & $py -m edge_tts --voice $v --rate=$rate --pitch=$pitch --text $text --write-media $out
}

Write-Host ""
Write-Host "Listo. Escucha las pruebas y dime cual te gusta."
Write-Host "Luego actualizo hacer_tts.ps1 con la voz que elijas."