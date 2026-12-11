# Genera locución (MP3) + subtítulos (VTT) con edge-tts
# Uso:
#   cd C:\Users\jsotob\Desktop\Canal\videos\video-01
#   powershell -ExecutionPolicy Bypass -File .\hacer_tts.ps1

$ErrorActionPreference = "Stop"

# 1) Detectar Python real (evitar el alias stub de WindowsApps) e instalar edge-tts
$py = $null
foreach ($c in @("py", "python", "python3")) {
  $cmd = Get-Command $c -ErrorAction SilentlyContinue
  if ($cmd -and $cmd.Source -notlike "*\WindowsApps\*") { $py = $cmd.Source; break }
}
if (-not $py) {
  # fallback: probar el alias por si ya apunta a Python real
  foreach ($c in @("python", "python3", "py")) {
    $cmd = Get-Command $c -ErrorAction SilentlyContinue
    if (-not $cmd) { continue }
    try { & $cmd.Source --version *> $null; if ($LASTEXITCODE -eq 0) { $py = $cmd.Source; break } } catch {}
  }
}
if (-not $py) {
  throw "No se encontro Python real instalado (solo el alias de Microsoft Store). Instala con: winget install Python.Python.3.12 --accept-source-agreements --accept-package-agreements  (luego cierra y abre PowerShell) o desde https://www.python.org/downloads/"
}
& $py -m pip install --upgrade edge-tts | Out-Null

# 2) Voces masculinas recomendadas para YouTube (enganche/atención):
#    es-US-AlonsoNeural   (masculina, neutra, directa)                <- RECOMENDADA para YouTube
#    es-MX-JorgeNeural    (masculina, neutro LatAm, seria)
#    es-AR-TomasNeural    (masculina, energética, acento argentino)
#    es-ES-AlvaroNeural   (masculina, firme, acento España)
#    es-CO-GonzaloNeural  (masculina, clara, Colombia)
#    Para ver todas: python -m edge_tts --list-voices | findstr es-
$voice = "es-US-AlonsoNeural"
$rate  = "+12%"   # energético pero más claro; si aún se siente rápido, baja a +10%
$pitch = "+1Hz"   # +1Hz le da un poco más de presencia; deja +0Hz si lo prefieres más grave

# 3) Generar audio + subtítulos
& $py -m edge_tts --voice $voice --rate=$rate --pitch=$pitch --file .\locucion.txt --write-media .\locucion.mp3 --write-subtitles .\locucion.vtt

Write-Host "Listo: locucion.mp3 y locucion.vtt (voz: $voice, rate: $rate)"
Write-Host "Tip: si la quieres aun mas energetica sube rate a +15%. Si suena apresurada, baja a +8%."