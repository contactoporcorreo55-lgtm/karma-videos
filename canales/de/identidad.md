# Identidad visual y sonora — Selbst Schuld (DE)

Es la identidad que el canal ya tiene publicada. Se sacó cuadro por cuadro del video de Nordsee (20:18) el 15-dic-2026. Regla del dueño: se mantiene este estilo y solo se mejora (calidad, tamaño de texto), no se cambia.
Hoja de estilo: `muestras/Selbst_Schuld_Estilo.jpg`.

## Paleta (medida en los cuadros del video)
| Uso | Hex |
|---|---|
| Fondo del escenario (negro cálido) | `#0E0B09` |
| Cielo de noche (ciudad, degradado morado) | `#1A1223` → `#3D273B` |
| Escenario carbón (variante azulada) | `#17181B` |
| Oro de reflectores, aros, líneas de mapa | `#D9A657` (brillo `#F3D9A4`) |
| Naranja de la mascota y de la sudadera del protagonista | `#E0622A` |
| Verde de dato positivo (bordes de tarjeta, flechas que suben) | `#1F9E6E` / `#54D999` |
| Rojo karma / dato negativo | `#CE3859` |
| Morado de los paneles 3D isométricos | `#7A4FAE` (relleno `#763496`) |
| Rosa neón (letreros de tienda) | `#C05F9A` |
| Cuadrícula azul (líneas `#2D0BA5` sobre fondo `#040628`) | `#2D0BA5` |
| Papel crema | `#E0CAA1` (textura de papel arrugado) |
| Texto claro | `#FFF4E6` |

## Tipografías (todas OFL, gratis)
- **Bebas Neue** (`@fontsource/bebas-neue`): texto gigante sobre tomas reales, cifras grandes, capítulos en papel y en fondo negro.
- **Inter Black / ExtraBold** (`@fontsource/inter`): títulos de escena en el escenario, con brillo dorado.
- **Inter Bold**, en mayúsculas y espaciado: línea de apoyo bajo el título ("DIESELBE MARKE • NORDSEE"), etiquetas.
- **Inter SemiBold**: barra de subtítulo y textos de tarjeta.

## Personajes
- **Mascota (presentadora del escenario):** cabeza redonda negra con aro de luz naranja-dorado, ojos de línea con una ceja levantada y sonrisa pícara; cuerpo de semicírculo naranja `#E0622A`. Aparece centrada bajo los reflectores, apuntando con un puntero o reaccionando. Variante semitransparente sobre tomas desenfocadas.
- **Protagonista 2D (stickman):** cabeza redonda negra con contorno naranja, dos ojos blancos de puntito y sonrisa; sudadera naranja; piernas oscuras finas. Camina de perfil por la ciudad de noche.
- **Monitos de línea neón:** personajes de contorno (naranja, azul, amarillo con casco y chaleco de obrero, ejecutivo con maletín dorado) para acciones: desmontar un letrero, firmar, hacer fila, subir una escalera de precios.

## Escenas del formato
1. **Escenario con reflectores:** dos o tres lámparas con conos de luz dorada, polvo flotando, mascota al centro, tarjetas a los lados (verde = positivo, rojo = negativo) con precio grande, título dorado arriba y línea de apoyo.
2. **Ciudad de noche:** edificios con ventanas cálidas, faroles, letreros de neón rosa, cielo morado, protagonista caminando.
3. **Mapa y líneas doradas:** silueta de Alemania o de Europa con puntos de ciudades, líneas curvas doradas que salen de un ícono circular.
4. **Paneles 3D isométricos:** bloques morados con borde neón dentro de paneles oscuros, tarjeta derecha con número grande dorado y píldora de texto abajo.
5. **Monitos de línea neón** en el escenario.
6. **Papel crema:** título en Bebas Neue arriba, logo o recorte grande, señal de prohibido o tachado rojo, iconos planos.
7. **Fondo negro texturizado:** cifra gigante en Bebas Neue, recortes con brillo (bandera, producto, lingotes).
8. **Cuadrícula azul:** ventanas con tomas del editor, recortes de producto, sticker "PRICE" en degradado.
9. **Texto gigante sobre toma real:** blanco, Bebas Neue, con sombra; letras que se dispersan al salir.
10. **Extras:** cuenta regresiva de película (5-4-3-2-1), fotos tipo polaroid, flash de luz, glitch, garabatos (X roja, check verde, signos de interrogación, "!!!").

## HUD
- Barra de subtítulo abajo: rectángulo oscuro `#130C14` con borde sutil, texto blanco Inter SemiBold.
- Letrero abajo a la izquierda: barra vertical dorada + lugar en Inter Black + subtítulo pequeño.
- Etiqueta pequeña arriba a la derecha en dorado ("SZENE 01 • STADT").
- Píldoras con borde neón para fechas y temas ("1997 • EIGENTÜMERWECHSEL").

## Mejoras (sin cambiar el estilo)
- Texto de tarjetas, subtítulo y HUD ~40 % más grande: el 64 % del tiempo de visualización es en TV.
- Render nativo en 1920×1080 y brillo más limpio.
- Todos los textos y botones en alemán ("ABONNIEREN", "KOMMENTIEREN"); nada en otro idioma.

## Sonidos
Definidos en Toblerone (2026-12-16), todos sintetizados por Claude (sin licencias de terceros); el código está en `videos/2026-12-16-toblerone/audio_de.py`.
- Cambio de plano: whoosh suave (360–4200 Hz); antes de una toma real, whoosh más grave.
- Golpe de impacto (plano con destello, cifras): golpe grave con cuerpo (48 Hz que cae) + whoosh invertido antes.
- Títulos de capítulo: metal grave (stab de 55 Hz saturado) + máquina de escribir.
- Escenas de papel y contadores: teclas de máquina de escribir.
- Sellos ("VERBOTEN", "BLOCKIERT"): golpe grave corto + tecla.
- Dinero, multas, recompras: caja registradora (clic + campana).
- Elementos que aparecen: tic agudo (1,2–1,8 kHz), nunca el mismo tono seguido.
- Momentos de karma: "tape-stop" (tono que se frena).
- Firma del canal en la frase final: dos notas graves de piano (La → Sol#) con golpe.
- Música: cama propia de documental oscuro (piano en menor en corcheas + drone grave + pulso suave), distinta en cada video (tonalidad, tempo y progresión por sección). Mezcla: narración al frente, música unos 18 dB debajo con compresión por la voz, efectos discretos; final a −14 LUFS.

## Diferencias con los otros canales
Bem Feito (PT) es verde de punta a punta (menta y lima, atardecer verde, Anton y Space Grotesk). Selbst Schuld es noche dorada y naranja con morado, Bebas Neue e Inter.
