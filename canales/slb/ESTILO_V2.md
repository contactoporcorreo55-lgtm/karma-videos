# Estilo v2 — "video dopamínico" (a partir del referente Prime del canal alemán, 17 dic 2026)

Lo aplicamos en TODOS los videos desde Prime. 100 % animación propia (no hay editor ni material real): todo lo que dice la voz se dibuja.

## Lo que medimos del referente (19:20 min)
- Un cambio de escena completo cada ~7 s, y dentro de cada escena algo entra/sale cada 1–2 s (textos, íconos, flechas, notas, sellos).
- Cada pantalla trae: etiqueta de tema arriba a la izquierda (y a veces otra a la derecha), título grande con brillo arriba, el elemento central, una nota de cinta escrita a mano y el sello del canal en una esquina. Nada se ve vacío.
- Recursos que se repiten: palabra-golpe a pantalla completa con brillo y humo; escenario con reflectores + personaje + tarjetas a los lados; rejilla neón con íconos que entran y se tachan; cifras que cuentan dentro de corchetes de visor; gráficas de línea/barras con reflector; mapas con pulso; papel con sello; líneas de "pensamiento" alrededor del personaje; la misma palabra repetida alrededor ("MASIVO" ×3); citas en tarjeta; botones de comentar/suscribirse varias veces; adelanto del siguiente video.
- Transiciones: rayo de luz diagonal, humo, franjas glitch, barrido, zoom. Sonido en cada entrada (pop, tic, golpe, whoosh, tecleo en los textos).

## Cómo lo hacemos nosotros (motion2.py + audio_v2.py)
- `M2.slam()` palabra-golpe · `M2.stage()` escenario con reflectores y tarjetas · `M2.neon()` rejilla neón con íconos y tachas · `M2.tape()` nota de cinta a mano · `M2.brackets()` corchetes · `M2.tags()` etiquetas de tema en esquinas · `M2.ThinkLines` · `M2.echo()` · transiciones `tr_slash`, `tr_smoke`, `tr_bars_glitch`.
- Sello del canal abajo a la derecha (`MC.BUG_POS='br'`), capítulo abajo a la izquierda, etiquetas de tema arriba.
- Audio v2: tecleo en cada título, tic+pop en cada etiqueta, golpe+boom en cada palabra-golpe, whoosh+brillo en el rayo de luz.
- Reglas fijas: cambio visual cada 1–2 s en los primeros 2 minutos y cada 2–3 s después; cada plano con ≥ 3 elementos + etiqueta + nota; textos centrados y sin encimarse (anti-encimado de marca_crumbl); cámara fija por plano (`cam=`) para que los empalmes no salten; revisión de todos los planos antes de entregar.
- Identidad: siempre ultravioleta #A646FF, ámbar #FFB830, magenta #FF2D95, aqua #2CE5C3, Lupe; la rejilla neón es violeta (no azul) y el humo es violeta oscuro.
