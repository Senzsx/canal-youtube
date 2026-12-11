# Prompts de animación con personajes/escenas (Video 01)

Objetivo: que NO se vea como PowerPoint. Son clips cinematográficos (personaje + sala de control + misiles/satélite) para montar sobre `locucion.mp3`.

## Herramienta recomendada (gratis)
- **Recomendada: Kling AI** — https://klingai.com (gratis con créditos diarios). Buena para escenas cinematográficas realistas y movimiento de cámara.
- **Alternativas gratis:** Hailuo AI (https://hailuoai.video), Pika (https://pika.art), Luma Dream Machine (https://lumalabs.ai/dream-machine). Los mismos prompts sirven; si uno se queda sin créditos, prueba otro.

## Cómo usarlo (paso a paso)
1. Entra a Kling (o la alternativa) y elige **Text to Video** (o Image to Video si generas una imagen base).
2. Pega el prompt de la escena. Ajusta: **16:9**, duración **5 s** (o la máxima gratis), modo estándar.
3. Genera 1–2 versiones por escena clave y descarga la mejor.
4. Genera solo los clips clave (A–D) primero para no gastar créditos. Si alcanzan, haz E y F.
5. Monta en **CapCut** (gratis): pon `locucion.mp3` de fondo, coloca los clips en el orden de abajo, rellena huecos con `frames/s0X.png` o con `video-01-animado.mp4`. Importa subtítulos `locucion.srt`.

**Negative prompt (si el campo existe):** `text, subtitles, watermark, logo, cartoon, anime, 3d pixar, gore, explosion, blood, deformed face, extra fingers, blurry, shaky camera, fast motion, modern smartphone`

**Regla de consistencia:** todos los clips usan el mismo estilo: "cinematic realistic 1980s Cold War film look, dark blue tones, red alarm accent, subtle film grain, 16:9, no on-screen text".

---

## Clip A — Gancho / sala de control (ALTA) — 0:00–0:25
**Prompt:**
Cinematic realistic 1980s Soviet military bunker control room at night, a lone male officer in uniform sitting in front of old green CRT monitors, a sudden red warning alarm flashes across the room, red light reflecting on his face, tense atmosphere, slow push-in camera, dark blue and red lighting, subtle film grain, no on-screen text, 16:9.

**Qué debe verse:** oficial solo, sala oscura, alarma roja encendiendo.

## Clip B — Pantalla detecta misiles (ALTA) — 1:10–1:45
**Prompt:**
Close-up cinematic shot of a 1980s Soviet early warning computer screen in a dark bunker, red alert interface showing 5 missile launch icons appearing one by one on a map, pulsing red glow, old CRT scanlines, tense mood, slow camera drift, realistic 1980s technology, no readable text, 16:9.

**Qué debe verse:** pantalla con 5 misiles apareciendo (tensión).

## Clip C — Misil ICBM (b-roll, tensión) (ALTA) — usar 2-3 s sobre el bloque de alarma
**Prompt:**
Cinematic realistic shot of an intercontinental ballistic missile launching into a dark night sky from a distant silo, bright orange exhaust plume, long exposure smoke trail, cold war tension, seen from far away, no explosion, no impact, slow motion, dramatic lighting, 16:9.

**Qué debe verse:** misil despegando de noche (solo lanzamiento, sin explosión).

## Clip D — La duda / decisión del oficial (ALTA) — 1:45–2:40
**Prompt:**
Cinematic close-up of a Soviet air defense officer in 1980s uniform holding a phone handset in a dark control room, red alarm light on his face, he pauses thinking with worried but calm expression, then makes a decisive call, realistic acting, shallow depth of field, slow camera movement, tense and human mood, 16:9.

**Qué debe verse:** el personaje dudando y decidiendo (momento humano).

## Clip E — Satélite y reflejo solar (causa) (ALTA) — 2:40–3:05
**Prompt:**
Cinematic realistic space scene, a Soviet early warning satellite orbiting above Earth near dusk, sunlight reflecting off high-altitude ice clouds over North America, a bright glare beam hitting the satellite sensor, calm educational but dramatic tone, slow orbit camera movement, detailed Earth horizon, 16:9.

**Qué debe verse:** satélite + reflejo en nubes (causa del falso aviso).

## Clip F — Cierre sobrio (MEDIA) — 3:05–3:45
**Prompt:**
Cinematic realistic shot of a Soviet officer sitting alone in a quiet dark control room after an alarm, monitors dim, he exhales in relief and looks down thoughtfully, somber and dignified mood, soft low light, slow zoom out, subtle film grain, 1980s setting, 16:9.

**Qué debe verse:** silencio después de la decisión, tono sobrio.

---

## Orden de montaje sugerido (con la locución)
- 0:00–0:12 Clip A (alarma/sala)
- 0:12–0:25 Clip C (misil despega, b-roll) o repetir A
- 0:25–1:10 Clip A variante / `s02`-`s04` animados en CapCut (contexto)
- 1:10–1:45 Clip B (pantalla 5 misiles)
- 1:45–2:10 Clip D (duda)
- 2:10–2:40 Clip D continúa (decisión) / `s08` en CapCut
- 2:40–3:05 Clip E (satélite/reflejo)
- 3:05–3:45 Clip F (cierre) + tarjeta final `s10`

## Trucos para que se vea "animado" (no PowerPoint)
- Genera clips de **5 s** y usa 2-3 por escena (cortes rápidos en momentos tensos).
- En CapCut agrega: movimiento de cámara (zoom/paneo), transiciones cortas (0.2–0.4 s), sonido de alarma/reloj suave (biblioteca de CapCut, gratis), y textos grandes animados solo en datos clave ("26 SEP 1983", "5 MISILES", "FALSA ALARMA").
- Si un clip sale raro, regenera: en IA de video la 2da/3ra toma suele salir mejor.
- Mantén la paleta: azul oscuro + rojo alerta (coherencia). 

## Plan mínimo si hay pocos créditos
Genera solo **A, B, D, E** (4 clips = los más importantes) y completa con `video-01-animado.mp4` o con las imágenes `s01-s10.png` animadas en CapCut. Eso ya elimina el efecto PowerPoint.