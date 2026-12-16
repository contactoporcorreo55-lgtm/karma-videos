# VARIACIÓN DE ESTRUCTURA — regla anti "contenido no auténtico" (video de Gabriel Signes)

## La fuente: el video de Gabriel Signes
Enlace: https://youtu.be/vbCeZq__nKc

Antes de producir, estúdialo completo: saca la transcripción (Nexlev get_video_transcript o watch_youtube_video_and_ask), tradúcela y escribe un resumen con sus puntos clave. Guárdalo en `canales/slb/gabriel_signes_resumen.md` para que quede en el sistema.

Lo que ya sacamos de ese video en el chat de Ya Les Tocó:
- YouTube desmonetiza por "contenido no auténtico" a los canales cuyos videos siguen siempre el mismo patrón: títulos con la misma fórmula, misma estructura de guion, videos armados igual. Pasa aunque el contenido sea bueno y aunque no sea IA.
- La variación tiene que ser real y constante en cada video. No sirve hacer un cambio cosmético justo antes de la revisión de monetización.

## Lo que el usuario dejó claro (muy importante)
- **NO se cambia el tipo de edición, ni el estilo, ni la identidad del canal.** Es lo que funciona en el nicho y lo que la audiencia reconoce: colores, tipografías, mascota, sonidos, calidad de animación, ritmo de 2–3 s y motion graphics se quedan siempre iguales.
- **Lo que varía es la ESTRUCTURA:** cómo se acomodan esas mismas piezas en cada video. No se inventan estilos nuevos para variar.
- Los títulos los decide el usuario. Tú solo puedes sugerir.
- Los guiones ya escritos y narrados no se tocan.

## Por qué en Se Lo Buscaron hay que cuidarlo todavía más
1. **Va a tener un solo formato: 100 % animación.** En Ya Les Tocó variamos también la proporción de tomas reales contra animación. Aquí esa palanca no existe, así que la variación tiene que salir de todo lo demás.
2. **Ya Les Tocó también es en español** y usa el mismo motor de animación, del mismo dueño. Si los dos canales se arman igual, YouTube puede verlos como contenido producido en serie. Además de variar contra sus propios videos, Se Lo Buscaron debe estructurarse distinto a Ya Les Tocó: identidad diferente, aperturas diferentes y marcas diferentes en el mismo periodo.

## Ficha de variación (obligatoria antes de construir cada video)
Lee `canales/slb/historial.md` (últimos 5 videos) y escribe la ficha del video nuevo. Ningún punto puede repetirse con el video anterior, y la apertura no puede repetirse en los últimos 5. Al terminar, agrega la ficha a `historial.md` con commit y push.

1. **Apertura (primeros 5–10 s)**, con las piezas del formato. Opciones:
   - mapa que se enciende;
   - cifra gigante sobre fondo negro;
   - la mascota reaccionando;
   - escena 2D de personajes en plena acción (in media res);
   - montaje rápido de 4–6 escenas animadas;
   - dato o cita en pantalla con su fuente;
   - papel cuadriculado con recortes ilustrados;
   - cuenta regresiva de película antes de una revelación;
   - pregunta en pantalla con el titular que se enfoca.
2. **Proporción de tipos de escena** (sustituye la proporción real/animación): cuánto de personajes 2D, cuánto de datos (gráficas, tarjetas, mapas), cuánto de papel o película, cuánto de mascota. Que cambie en cada video; por ejemplo, uno cargado a personajes y el siguiente a mapas y datos.
3. **Orden y duración de los bloques:** no siempre gancho → historia → caída → datos → cierre. Alterna empezar por el final, por la caída, por un rival o por México. Varía cuánto dura cada bloque.
4. **Duración de planos:** dentro del ritmo de 2–3 s, cambia el patrón (más planos cortos en un bloque, uno más largo con mucho movimiento interno en otro). Nunca una imagen quieta.
5. **Capítulos:** mismos fondos del canal, pero cambia en cuál cae cada capítulo (papel, película, escenario, cuadrícula).
6. **Transiciones:** las del canal (barrido, humo, zoom, falla digital, iris, etc.), combinadas en distinto orden y proporción. Cambia también cada cuántos cortes hay transición animada.
7. **Pregunta para comentarios y botones de suscribirse:** posición variable. La pregunta entre el 35 % y el 65 % del video; los botones en minutos distintos a los del video anterior.
8. **Música:** una pista distinta en cada video, del mismo estilo del canal. Cambia tonalidad, tempo y patrón de batería; no reutilices la misma.
9. **Tipos de gráfica:** barras, línea, mapa, comparación lado a lado, contador, línea de tiempo, bloques 3D, pastel. Elige según el tema, no la misma lista siempre.

**Extra para Se Lo Buscaron:** varía también qué motion graphic protagoniza cada video (rayos, círculo a mano, sellos, palabra que vuela, rutas en mapa). Todos pueden aparecer, pero el que más se repite no debe ser el mismo dos videos seguidos.

## Títulos y guiones (lo decide el usuario, pero tenlo presente)
- Títulos: no usar la misma fórmula dos videos seguidos ni en más de 2 de cada 5. Rotar estructuras: pregunta, cifra, consecuencia, antes contra ahora, el error concreto, la frase de karma. "KARMA" puede ir en algunos títulos, no en todos. La skill `selobuscaron-guiones` tiene una fórmula fija de título; consúltalo con el usuario antes de repetirla en todos los videos.
- Guiones nuevos: variar el tipo de gancho (escena, cifra, pregunta, cita, contraste), el orden de las secciones y la pregunta para comentarios. El cierre conserva la idea del canal, pero puede rotar entre 3–4 versiones si el usuario lo aprueba.

## Ejemplo de ficha real (Ya Les Tocó · KFC, 16-dic-2026), para no repetirla en Se Lo Buscaron
- Apertura: mapa de EE. UU. que enciende Texas.
- 34 % de tomas reales del editor (en Se Lo Buscaron, 0 %).
- Comentarios en 8:43 (47 % del video).
- Suscribirse en 3:54, 11:53 y 18:20.
- Música: pulso oscuro en re menor, 88 bpm.
- Transiciones en casi todos los cortes, rotando barrido, humo, zoom y falla digital.

## Añadidos tras estudiar el video (15-dic-2026, detalle en `gabriel_signes_resumen.md`)
- **Duración de planos con dispersión real:** nada de planos de la misma duración. Dentro de la media de 2–3 s, rango aproximado de 1.2 a 4.5 s y patrón distinto en cada video. Se revisa con el histograma del shotlist antes de renderizar.
- **Movimiento de cámara rotado:** acercamiento, alejamiento, paneo, paralaje, mano suave y giro, con intensidad variable. Nunca el mismo movimiento en dos planos seguidos ni la misma plantilla de cámara en todo el video.
- **Entrada completa variada:** cambian los primeros 30–60 s enteros (número de planos, orden y momento del primer título o capítulo), no solo el tipo de apertura.
- **Efectos y música sintetizados con parámetros nuevos en cada video** (tonos, envolventes, reverberación), sin cambiar el juego de sonidos del canal.
- Recordatorio: buenas vistas y buenos comentarios no protegen de la desmonetización. La ficha se hace siempre.
