# Identidad visual y sonora — Bem Feito (PT-BR)

Aprobada por el usuario el 14 de diciembre de 2026, en el primer video (Garoto).

## Paleta
| Uso | Color |
|---|---|
| Fondo oscuro | `#04201b` / `#021310` |
| Menta (acento principal, aros de luz, bordes) | `#3dffb0` / `#7dffc4` |
| Lima (contadores, resaltados) | `#e6ff3c` / `#d8ff5a` |
| Coral (lo negativo, el "karma", los ejecutivos) | `#ff4f5e` |
| Texto claro | `#effff7` |
| Papel crema | textura `texturas/fundo_papel.png` |

## Tipografías
- **Anton**: textos enormes, títulos de capítulo, números gigantes.
- **Space Grotesk**: tarjetas, subtítulos y etiquetas.
- **Montserrat ExtraBold/Bold**: HUD de las escenas animadas.
- **Permanent Marker**: stickers y anotaciones a mano.
- **DM Serif Display**: bloque de texto con serifa junto al ícono neón.

## Formato 2D de personajes = motor HUMANO 2.0 en verde
Es el formato que el usuario aprobó en el chat "Formato de video HUMANO 2.0". El código está en `motor/` (`rig_base.py`, `hud_base.py`, `fin_base.py`, `bf.py`).

**Personaje**
- Stickman alto y delgado, de perfil mirando a la derecha.
- Cabeza pequeña negra, dos ojos de puntito blanco y sonrisa de línea.
- Brazos muy finos, piernas largas oscuras y zapatos con borde de luz menta.
- Torso con sudadera de color plano.
- Protagonista en verde `#2fd690`; ejecutivos y antagonistas en coral `#ff4f5e`; extras grises, desenfocados y al fondo.

**Primer plano (`bust`)**
- Cabeza enorme con aro de luz menta y cejas expresivas.
- Líneas neuronales que salen de la cabeza.

**Ambiente**
- Cielo de atardecer verde en degradado y conos de luz de lámparas.
- Bruma, partículas flotando, bloom, grano de película y viñeta.

**HUD**
- Contador grande en lima con brillo y leyenda pequeña espaciada.
- Letrero abajo a la izquierda con barra menta ("VILA VELHA, ES" + subtítulo).
- Texto pequeño en la esquina superior derecha ("NATAL 2026", "ERRO Nº 1").
- Título final centrado sobre fondo oscurecido.

**Animación**
- Caminar con piernas y brazos.
- Gestos: llevar la mano a la oreja, sostener objetos.
- Parpadeo, mirada que se mueve, líneas neuronales que crecen y contadores que suben.
- Zoom y paneo lento en cada plano, con un cambio cada 2–4 s.

**Regla del usuario:** máxima calidad, la mayor cantidad posible de animación y de representación visual. Cada frase importante del guion se representa en pantalla.

## Escenas de apoyo (identidad v2)
Plantillas en `motor/escenas_v2.html`. Usan las fuentes de `@fontsource` y las texturas de `texturas/`.
1. **Escenario con reflectores:** dos lámparas con conos, tarjetas comparativas y barra de subtítulo abajo.
2. **Gráfica o dato con fuente:** panel isométrico con borde menta sobre el mapamundi granulado. La fuente siempre visible.
3. **Capítulo en papel real:** "ERRO NÚMERO UM: …" en Anton, con recortes PNG del editor e ilustración plana.
4. **Película vieja/VHS:** número gigante, polvo, rayones y línea de glitch.
5. **Ícono neón menta sobre negro granulado:** con texto en serifa.
6. **Toma real del editor:** texto condensado gigante, X/check/flecha blancos con brillo y sticker lima.

## Sonidos (demo aprobada)
- Whoosh en los cortes.
- Pops tipo marimba en los textos.
- Woodblock en los contadores.
- Campana en los datos clave.
- Sub boom en las revelaciones.
- Sting de dos notas "bem feito" en el cierre.

Todo sintetizado; no se usan bancos ajenos.

## Diferencias con los otros canales
Selbst Schuld (DE) usa fondo oscuro, reflectores dorados y una mascota negra con borde naranja. Bem Feito es verde de punta a punta: atardeceres, aros y HUD, más el personaje de perfil del motor HUMANO 2.0.

Todos los textos en pantalla, botones incluidos, van en portugués de Brasil.

## Paleta ampliada (15-dic-2026, a pedido del usuario)
Cada canal tiene un color principal (DE naranja, PT verde, FR azul, ES rojo) y combina varios acentos, como el canal alemán. Hoja de referencia: `muestras/Bem_Feito_Estilo.jpg`.

| Uso | Color |
|---|---|
| Noche verde / escenario | `#04201B` |
| Cielo noche turquesa | `#0B2A2E` |
| Escenario carbón | `#121A18` |
| **Menta, color PRINCIPAL** (aros, HUD, bordes) | `#3DFFB0` |
| Verde dato positivo / protagonista | `#2FD690` |
| Lima (contadores, stickers) | `#E6FF3C` |
| Amarillo Brasil (cifras clave) | `#FFD23F` |
| Coral (karma / negativo) | `#FF4F5E` |
| Turquesa (bloques 3D) | `#14B8A6` |
| Violeta (letreros neón) | `#8B5CF6` |
| Verde cuadrícula | `#0E7C66` |
| Papel crema | `#EFE4C9` |

**Reglas de uso:**
- El verde manda en todo lo que hago yo (~60 % de mis gráficos).
- Lima y amarillo Brasil van en cifras y stickers.
- Coral, solo para lo negativo o el karma.
- Turquesa y violeta, como acentos de bloques 3D y letreros.
- El material real del editor no lleva colores del canal; solo los textos que van encima.
