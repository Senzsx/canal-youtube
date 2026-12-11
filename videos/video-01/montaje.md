# Montaje rápido (Video 01) — objetivo: terminar en 2 horas

## Plan de 2 horas (realista)
- **0:00–0:20** Elegir opción y confirmar hechos clave (ya hecho).
- **0:20–0:45** Leer el guion en voz alta y ajustar palabras raras. Verificar 3 hechos críticos en `fuentes.md`.
- **0:45–1:05** Generar voz TTS (`hacer_tts.ps1`) y escucharla completa. Si una frase suena rara, editar `locucion.txt` y regenerar.
- **1:05–1:35** Conseguir/generar 6-8 visuales (escenas 1,2,3,5,6,7,9,11). No hace falta una imagen por frase: reutiliza con zoom/pan.
- **1:35–1:55** Montar en Clipchamp/CapCut/DaVinci: colocar audio, alinear visuales por bloque, agregar subtítulos (VTT), música suave opcional.
- **1:55–2:00** Exportar 1080p, ver 30 segundos al azar, anotar aprendizajes en `notas.md`.

## Montaje (sin ffmpeg, fácil en Windows)
1. Abre **Clipchamp** (viene en Windows) o CapCut.
2. Importa `locucion.mp3` y tus imágenes.
3. Coloca el audio en la pista principal.
4. Pon imágenes según bloques del `guion.md` (marca de tiempo aproximada):
   - 0:00 Escena 1 (alarma)
   - 0:25 Escena 2 (mapa 1983)
   - 0:35 Escena 3 (búnker)
   - 0:55 Escena 4/5 (diagrama + primer misil)
   - 1:20 Escena 6 (5 misiles)
   - 1:45 Escena 7 (3 dudas)
   - 2:10 Escena 8 (decisión)
   - 2:35 Escena 9 (causa técnica)
   - 3:00 Escena 10 (cierre humano)
   - 3:30 Escena 11 (tarjeta final)
5. Importa subtítulos: `locucion.vtt` (si el editor no acepta VTT, conviértelo a SRT con una herramienta online o regenerar).
6. Añade movimiento suave (zoom in lento) a imágenes estáticas para evitar monotonía.
7. Exporta: 1080p, 30fps, mp4.

## Montaje con ffmpeg (cuando lo instales, opcional)
Ejemplo simple (audio + una imagen fija, para prueba rápida):
```powershell
ffmpeg -loop 1 -i escena-01.png -i locucion.mp3 -c:v libx264 -tune stillimage -c:a aac -b:a 192k -pix_fmt yuv420p -shortest borrador.mp4
```

## Subtítulos
- `hacer_tts.ps1` genera `locucion.vtt` automáticamente junto al audio.
- Revisa el VTT: a veces parte frases raro; corrige saltos de línea manualmente si hace falta.
- Regla: máximo 2 líneas por subtítulo, ~35-42 caracteres por línea.

## Música (opcional, con cuidado)
- Solo música libre de derechos (YouTube Audio Library / Pixabay Music) y volumen bajo (-20 dB respecto a voz).
- Para este tema funciona mejor un pulso ambiente que música melodramática.