# Historial de videos — Se Lo Buscaron (relanzamiento)

Leer los últimos 5 antes de cada video nuevo. Ningún punto puede repetirse con el video anterior; la apertura no se repite en los últimos 5.

## 1. Kavak — "A Kavak (por fin) le está llegando su KARMA…" (mié 16 dic 2026)
- **Formato:** C "documental ilustrado" (escenas de día con personajes HUMANO 3.0 + paneles oscuros + hoja de expediente). 100 % animación propia.
- **Apertura (0–20 s):** escena de personajes (dos empleados que cuchichean) + cuatro insertos rápidos (humo, factura que no cuadra, cinta de robo) → revelación en panel oscuro: el auto cangrejo. Tipo de gancho del guion: revelación/apodo (no escena con fecha).
- **Proporción:** escenas de día y crema ≈ 55 %, paneles oscuros ≈ 33 %, expediente ≈ 12 %.
- **Orden de bloques:** gancho → mapa de 3 promesas → origen comprimido → ascenso (pandemia, rondas) → expansión sin freno → quejas (caso Israel) → pregunta → caída (despidos, valuación) → paralelo Carvana → investigación (Antonio, Iván, autos cangrejo) → respuesta de Kavak → giro 2026 (ronda, crédito) → lección → próximo video → cierre.
- **Duración de planos:** 228 planos base (≈431 con acercamientos), de 1.1 s a 12 s; media 5.5 s antes de partir.
- **Transiciones:** corte seco entre escenas de día; al entrar/salir de panel o papel rotan barrido, zoom, falla, niebla.
- **Pregunta para comentarios:** 49 % (min ≈ 10.4). Suscripción a mitad: min 5.7.
- **Música:** pista propia en re menor, 102 bpm (Re m–Si b–Fa–Do), arpegio pulsado; semilla de efectos 16.
- **Gráficas usadas:** contador, barras, línea que sube, línea que se desploma, mapa mundial con países que se encienden/tachan, mapa de México, balanza, comparación de tarjetas, pastel de 1 %.
- **Motivos visuales propios:** auto cangrejo (tenazas), auto unicornio (cuerno), billetes que caen al fuego, grúa, cinta de "ASEGURADO", sala de pantallas.
- **Narración:** provisional (Piper es_MX) para cronometrar; al llegar la de ElevenLabs se re-cronometra con tiempos.py y se vuelve a renderizar.

## 2. Crumbl — "Crumbl se lo buscó (y ahora lo está pagando)" (jue 17 dic 2026)
- **Formato:** C "documental ilustrado" + plantilla nueva de **cuadrícula** (pizarrón azul con plumón) para explicar el flujo del dinero. 100 % animación propia.
- **Apertura (0–10 s):** cifra gigante en panel oscuro ($20,000,000 con billetes que caen) → tienda que abre con confeti → celular con video viral → letrero rosa que se descuelga. Distinta a Kavak (escena de personajes).
- **Proporción:** insertos crema ≈ 45 %, paneles oscuros ≈ 30 %, escenas con personajes ≈ 15 %, cuadrícula ≈ 10 %.
- **Orden de bloques:** gancho (cierre en Alabama, -116 tiendas, $60 M a la matriz) → adelanto de 3 cosas → origen (Utah, primos, caja, menú-reloj) → el contrato (8 % + 2 %) → ascenso (55→700) → primera grieta (2023) → escándalos (trabajo infantil, app, rivales, Warner) → los documentos (comisiones, repartos, proveedora) → la dueña de ejemplo → multas y cierres → pregunta → sodas sucias y Tajín → México (Roma Norte) → sacudida (fundadores, despidos, quiebras) → Chip City → lección 2 → sigue viva → karma → cierre.
- **Pregunta para comentarios:** ≈ 58 % (min ≈ 10.9), con botón "COMENTA AQUÍ". Suscripción a mitad: min ≈ 4.5 y al cierre.
- **Música:** pista propia en la menor, 108 bpm (Am–F–C–G), marimba sincopada 3+3+2; semilla de efectos 21.
- **Gráficas usadas:** contador, barras que crecen por años, línea que se desploma, mapa de EE. UU. con puntos (tiendas) y estados, mapa de México con pines, pastel de galleta (8 %, 10 %), flujo de monedas tienda→central, línea del tiempo en cuadrícula, comparación de tarjetas.
- **Motivos visuales propios:** caja rosa alargada, galletas por sabor, letrero que se descuelga, monedas que suben a la central, multas, reloj de la semana, sodas sucias, dados (apuestas).
- **Revisión v2 (16 dic):** branding fijo (sello "SE LO BUSCARON" arriba a la izquierda, 10 capítulos con tarjeta ultravioleta de entrada y etiqueta abajo a la izquierda), anti-encimado automático (`marca_crumbl.py`: stickers/palabras/cifras se mueven o se quitan si tapan contenido), reencuadres suaves en insertos y cuadrícula (no cortan títulos), barras de un solo dato fusionadas, personajes que ya no salen de cuadro.
- **Lección técnica:** `estilo3.cam3()` usa un contador global; al renderizar por tramos con planos "dummy" cambia la cámara de un mismo plano entre tramos (salto en el empalme). En videos nuevos pasar siempre `cam=` fijo o determinista por plano. Verificar empalmes con el análisis de diferencias entre cuadros.

## 3. Prime — "Prime está pagando las consecuencias (y Logan Paul también)" (vie 18 dic 2026)
- **Formato:** estilo v2 "dopamínico" (ver `ESTILO_V2.md`): golpes de palabra con brillo sobre humo, escenario con reflectores y tarjetas, rejilla neón con íconos que se tachan, etiquetas de tema arriba en cada pantalla, notas de cinta a mano, corchetes. Mezclado con escenas de personajes (pódcast, ring, súper, tribunal) y paneles de cifras. 100 % animación propia; sin logos reales (botellas y latas genéricas con "PRIME" en nuestra fuente).
- **Apertura (0–10 s):** golpe de palabra a pantalla completa ("SE PUSO DE MODA / ODIAR A PRIME") → botella + micrófono + X → Logan en el pódcast. Gancho del guion: cita del propio dueño. Distinta a Kavak (personajes) y Crumbl (cifra gigante).
- **Estructura:** juicio con 5 acusados (lista de culpables que se va tachando) + el nombre que falta (Logan). Capítulos: origen, acusados 1–4, la gente que la probó, México, acusado 5, veredicto, karma.
- **Ritmo:** 210 planos base → 597 subplanos (≈1.5 s en los primeros 2 min, ≈2.1 s después).
- **Pregunta para comentarios:** ≈ 45 % (min ≈ 8.0), "¿quién tiene la culpa de verdad?" con rejilla neón de acusados y botón.
- **Música:** pista propia en re menor, 116 bpm (Re m–Si b–Sol m–La), pluck sintetizado; semilla de efectos 34 (`audio_prime.py`).
- **Gráficas usadas:** contadores, barras (Reino Unido 2023 vs 2024), línea que cae, mapa mundial con países (Canadá, Australia, Reino Unido, EE. UU.), mapa de México, pastel 20 %, comparación de tarjetas, línea del tiempo (Bodyarmor), balanza.
- **Motivos visuales propios:** botella deportiva por colores, lata con 200 MG, refrigerador lleno, línea de embotellado vacía, coco, guantes, micrófono de pódcast, lista de culpables.
- **Herramientas nuevas:** `fabricas.py` (fábricas compartidas + `split` con ritmo rápido al inicio), `piezas_prime.py` (incluye `docb`: hoja grande y legible), etiquetas neón auto-ajustadas, citas y comparaciones con tamaño de letra automático.
