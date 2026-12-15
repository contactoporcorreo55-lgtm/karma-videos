# Motor de producción Bem Feito (formato HUMANO 2.0 en verde)

Flujo usado en el primer video (Garoto, 16-dic-2026):

1. **Transcribir la narración** con faster-whisper (`small`, int8, `word_timestamps`).
   - Decodificar antes a f32 con ffmpeg: la versión de PyAV de esta sesión falla con mp3.
   - Corregir a mano los errores del inicio y los nombres propios (Kantar, Cade…). Resultado: `words.json`.
2. **Lista de material**: `material.py` busca la frase de cada momento con `anchors.find()` y escribe el CSV, que se sube como Google Sheet.
3. **Guion de planos**: `videos/<video>/shotlist.py` es una lista de `(frase ancla, fábrica)`.
   - `build()` calcula los tiempos.
   - `split_long()` corta todo lo que dura más de 4.6 s en planos de unos 3.5 s con *punch-in*, sin repetir la animación.
4. **Revisar** con `contact.py` (hoja de contactos, un cuadro por plano) antes de renderizar.
5. **Renderizar** con `render.py A B out.mp4` en 2 procesos paralelos (0–mitad y mitad–fin).
   - En 2 núcleos va a unos 0.45x del tiempo real.
   - Cada proceso usa unos 1.5 GB de RAM, así que no correr un tercero en paralelo.
6. **Sonido**: `audio.py` genera `sfx.wav` (whoosh en cortes, pops, woodblock en contadores, boom en sellos y títulos, sting "bem feito") y una cama musical suave. Se mezcla con la narración a -14 LUFS.
7. **`post.py`** genera:
   - el mapa de tiempos (CSV);
   - un overlay MOV con alfa (qtrle) por cada hueco de material del editor.

Las fábricas de escenas están en `scenes.py`:
- `scene` / `closeup` (personajes HUMANO)
- `paper`, `film`, `neon`, `datacard`, `bars`, `linechart`
- `stage_cards`, `brmap`, `africa`, `title_card`
- `real_slot` (hueco del editor)
- overlays `ov_*` y botones `btn_layer('sub'|'com')`

## Reparto real / animado (regla del usuario desde el primer video)
- Objetivo: ~60 % tomas reales de la marca, con texto, números, stickers e íconos encima (overlays con alfa). El resto es mío: HUMANO, gráficas, datos y fondos crema/negro/cuadrícula con recortes PNG del editor (`board()`).
- La animación HUMANO va solo donde no hay imagen real posible o donde luce más: historia de 1929, peleas o discusiones, prueba a ciegas, fila de gente, adelanto.
- El gancho (primer minuto) es casi todo tomas reales con texto grande.
- `shotlist2.py` es el ejemplo. `RM(...)` define cada hueco real con su descripción, búsqueda, fuente y prioridad; `material2.py` genera la lista para el editor.
