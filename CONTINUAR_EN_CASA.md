# Continuar en casa (leer primero)

Este repo es el proyecto del canal de YouTube (variado, todo público, enfoque semi-asistido con IA). Aquí está todo lo que se trabajó para continuar en la PC de casa.

## Estado actual (Video 01)

- **Formato:** microhistoria / hecho real con tensión.
- **Tema:** Stanislav Petrov y la falsa alarma nuclear del 26 de septiembre de 1983 (sistema Oko / satélite Kosmos-1382).
- **Voz elegida:** `es-US-AlonsoNeural` (edge-tts), `rate=+12%`, `pitch=+1Hz` (masculina, ritmo YouTube; +15% quedó apresurada).
- **Guion:** `videos/video-01/guion.md` (por bloques) y texto limpio de locución `videos/video-01/locucion.txt`.
- **Audio/subs generados:** `videos/video-01/locucion.mp3` y `videos/video-01/locucion.srt` (también `.vtt`).
- **Fuentes verificadas:** `videos/video-01/fuentes.md` (incluye confirmación de Kosmos-1382 en APS News).
- **Video borrador (motion graphics/diapositivas animadas):** `videos/video-01/video-01.mp4` (1080p, ~3:10). Las imágenes base están en `videos/video-01/frames/s01-s10.png`.
- **Video animado más dinámico:** `videos/video-01/video-01-animado.mp4` puede existir si terminó el render; si no, se regenera con `render_animado.py` (ver abajo).
- **Pendiente (lo que pidió el usuario):** que NO se vea como PowerPoint, sino animación con personaje/misiles/satélite. Ver `videos/video-01/prompts-animacion-personajes.md`.

## Qué quedó instalado en la PC donde se creó esto (Windows)

- Python real: `C:\Users\jsotob\AppData\Local\Programs\Python\Python314\python.exe` (también existe alias de Microsoft Store; usar Python real).
- Paquetes pip (en ese Python): `edge-tts==7.2.7`, `Pillow==13.0.0` (y dependencias).
- ffmpeg: instalado con `winget install Gyan.FFmpeg` (build completo). Ruta típica de WinGet: `...\Microsoft\WinGet\Packages\Gyan.FFmpeg_*\ffmpeg-*\bin\ffmpeg.exe`.
- git 2.56.0.

> Nota: las rutas de Python/ffmpeg pueden cambiar en otra PC. Los scripts fueron ajustados para detectar Python/ffmpeg cuando sea posible; si falla, editar la ruta al inicio del script.

## Cómo preparar la PC de casa (Windows)

1. Instalar Python 3.12+ (real, no el alias de Store):
   ```powershell
   winget install Python.Python.3.12 --accept-source-agreements --accept-package-agreements
   ```
   Cierra y abre PowerShell.
2. Instalar ffmpeg:
   ```powershell
   winget install Gyan.FFmpeg --accept-source-agreements --accept-package-agreements
   ```
   Cierra y abre PowerShell (para que entre al PATH).
3. Instalar dependencias Python:
   ```powershell
   cd <carpeta-del-repo>\videos\video-01
   python -m pip install -r ..\..\requirements.txt
   ```
4. (Opcional) comprobar:
   ```powershell
   python --version
   ffmpeg -version
   python -m edge_tts --version
   ```

## Regenerar cosas

### Locución (MP3 + subtítulos VTT)
```powershell
cd videos\video-01
powershell -ExecutionPolicy Bypass -File .\hacer_tts.ps1
```
Genera `locucion.mp3` y `locucion.vtt`. (Ajustar voz/rate en el script).

### Convertir VTT a SRT
```powershell
python .\vtt_a_srt.py
```

### Renderizar frames base (PNG)
```powershell
python .\render_frames.py
```

### Renderizar video animado (zoom/paneo/fundidos) con ffmpeg
```powershell
python .\render_animado.py
```
Salida: `videos/video-01/video-01-animado.mp4` (usa `frames/s01-s10.png` + `locucion.mp3`).

## Siguiente paso recomendado (animación real, no PowerPoint)

Usar **Kling AI** (https://klingai.com, gratis con créditos diarios) en modo *Text to Video* (16:9, 5s). Alternativas gratis: Hailuo AI (https://hailuoai.video), Pika (https://pika.art), Luma (https://lumalabs.ai/dream-machine).

Abrir `videos/video-01/prompts-animacion-personajes.md` y generar los clips clave en este orden: **A, B, D, E** (gancho/sala, pantalla 5 misiles, oficial duda/decide, satélite/reflejo). Luego C y F si hay créditos.

Montar en **CapCut Desktop** (https://www.capcut.com, gratis):
1. Importar `locucion.mp3`, `locucion.srt` y los clips descargados.
2. Poner clips en orden (ver el archivo de prompts). Rellenar huecos con `video-01-animado.mp4` o con las imágenes `frames/`.
3. Añadir subtítulos (importar SRT), textos animados solo para datos clave ("26 SEP 1983", "5 MISILES", "FALSA ALARMA").
4. Exportar 1080p 30fps MP4.

## Estructura del proyecto

- `00-canal/canal.md` — identidad/reglas del canal.
- `00-canal/proceso.md` — checklist de producción (repetible).
- `videos/video-01/` — todo el Video 01.
- `requirements.txt` — dependencias Python.

## Nota sobre el render en curso

Al momento de subir este repo, `render_animado.py` podía seguir corriendo en la PC original (genera clips en `tmp_anim/` y luego concatena). `tmp_anim/` está en `.gitignore`. Si `video-01-animado.mp4` no está o está incompleto, simplemente ejecuta `python videos/video-01/render_animado.py` en casa.