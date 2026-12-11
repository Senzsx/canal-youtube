# Prompts de animación (Video 01) — recomendación gratis

## Recomendación (gratis)
- **Para animar escenas (clips): Pika** — https://pika.art (plan gratis con créditos). Es la opción más simple para convertir tus imágenes en video con movimiento.
- **Para montar el video final: CapCut Desktop** — https://www.capcut.com (gratis). Ahí juntas clips + `locucion.mp3` + `locucion.srt`.

**Flujo recomendado (ahorra créditos):**
1. En Pika usa **Image-to-Video** (sube una imagen de `videos/video-01/frames/`) y pega el *Motion prompt* de abajo. Así mantienes coherencia visual.
2. Genera solo **3–5 clips clave** (los de mayor impacto). El resto déjalo con las imágenes animadas en CapCut (zoom/paneo/fundido) o con `video-01-animado.mp4` cuando termine de generarse.
3. Duración por clip: 3–4 s (luego lo alargas en CapCut con velocidad/corte o generas 2 tomas).
4. Formato: 16:9. Desactiva texto/logo incrustado si la herramienta lo permite.
5. Descarga los clips y móntalos en CapCut sobre la locución (reemplaza la imagen fija en ese tramo).

> Nota: los prompts están en inglés (funcionan mejor en modelos de video). Debajo de cada uno hay un objetivo en español.

---

## Ajustes generales (Pika)
- **Modo:** Image-to-Video (recomendado) o Text-to-Video si no usas imagen base.
- **Motion/strength:** bajo-medio (2–4/10 si hay control); queremos movimiento sutil, no deformaciones.
- **Negative prompt (pegar si hay campo):** `text, subtitles, watermark, logo, deformed, blurry, extra fingers, cartoon, 3d render, gore, explosion, realistic violence, shaky camera, fast motion, morphing face`

## Estilo base (coherencia) — añadir al final si usas Text-to-Video
`cinematic documentary graphic style, dark blue-black palette, cold war control room mood, subtle film grain, soft volumetric light, slow camera motion, 16:9, no text, no logos`

---

## Clip A (GANCHO) — usar `frames/s01.png`
**Tramo:** 0:00–0:25 (gancho) | **Prioridad:** ALTA
**Motion prompt:**
`Slow cinematic push-in toward the red warning monitor, subtle screen flicker and red glow pulsing, faint dust particles in the air, tense atmosphere, smooth stable camera, minimal movement, dramatic lighting`
**Objetivo (ES):** zoom lento al monitor rojo con parpadeo sutil; tensión inmediata.

## Clip B (ALERTA 5 MISILES) — usar `frames/s06.png`
**Tramo:** 1:20–1:45 (escala la alarma) | **Prioridad:** ALTA
**Motion prompt:**
`Red warning lights pulsing rhythmically, subtle scanline flicker on the interface, slight camera shake tension then stabilize, glowing red numbers, urgent but controlled motion, cinematic documentary`
**Objetivo (ES):** pulsos rojos y parpadeo de interfaz para mostrar escalada (1→5 misiles).

## Clip C (DECISIÓN) — usar `frames/s08.png`
**Tramo:** 2:10–2:40 (Petrov reporta falsa alarma) | **Prioridad:** ALTA
**Motion prompt:**
`Slow close-up drift, soft red alarm light fading to calm green ambient light, gentle breathing room atmosphere, subtle shadow movement, emotional restrained cinematic feel, stable camera`
**Objetivo (ES):** la tensión baja (rojo → calma) cuando reporta falsa alarma.

## Clip D (CAUSA / SATÉLITE) — usar `frames/s09.png`
**Tramo:** 2:40–3:05 (explicación técnica) | **Prioridad:** MEDIA-ALTA
**Motion prompt:**
`Satellite slowly orbiting above Earth, sunlight gently reflecting off high-altitude clouds, soft light beam moving toward satellite sensor, calm educational infographic motion, smooth clean animation`
**Objetivo (ES):** mostrar el reflejo solar en nubes altas llegando al satélite (Kosmos-1382) de forma clara.

## Clip E (CIERRE) — usar `frames/s10.png`
**Tramo:** 3:15–3:45 (mensaje final) | **Prioridad:** MEDIA
**Motion prompt:**
`Slow zoom out, soft fading light, quiet contemplative atmosphere, subtle film grain, minimal motion, dignified somber ending, stable camera`
**Objetivo (ES):** cierre sobrio que deja respirar la frase final.

---

## Opcionales (si te quedan créditos)

## Clip F (BÚNKER) — usar `frames/s03.png`
**Motion prompt:**
`Dim control room with old CRT monitors softly glowing green, faint flicker on screens, slow lateral camera drift, lonely night atmosphere, subtle smoke/dust, cinematic`

## Clip G (SISTEMA OKO / DIAGRAMA) — usar `frames/s04.png`
**Motion prompt:**
`Clean animated infographic feel, subtle glowing line moving from satellite to signal to screen, soft pulse on alert icon, smooth minimal motion`

---

## Si usas Text-to-Video (sin imagen base)
Pega primero el estilo base y luego la escena. Ejemplo para Clip A:
`Cinematic documentary graphic style, dark blue-black palette. Dark Cold War control room at night, one empty operator chair facing a glowing red warning screen that reads LAUNCH, slow cinematic push-in, subtle red screen flicker, faint dust particles, tense atmosphere, 16:9, no text, no logos.`

## Montaje final en CapCut (gratis)
1. Importa `locucion.mp3`, `locucion.srt` y los clips generados (A–E) + las imágenes restantes.
2. Reemplaza en la línea de tiempo las escenas A–E por sus clips.
3. Mantén las otras escenas con zoom/paneo suave (CapCut > Animación > Entrada/Combinación).
4. Importa `locucion.srt` (Subtítulos > importar). Revisa cortes.
5. Exporta 1080p, 30 fps, MP4.

## Nota sobre créditos gratis
Pika/Luma/Kling dan créditos gratuitos limitados (cambian con el tiempo). Por eso la estrategia es: **animar solo 3 clips clave (A, B, D)** y resolver el resto en CapCut. Si se acaban, el video `video-01-animado.mp4` (motion graphics) + CapCut ya te da un resultado animado completo.