# CONTEXTO COMPLETO — Relanzamiento de "Se Lo Buscaron" con animación propia

Lee esto completo antes de hacer cualquier cosa. Es el resumen de todo lo trabajado en el chat de Ya Les Tocó (español) y de cómo vamos a producir ahora Se Lo Buscaron.

## 1. Quién es el usuario y qué tenemos
- El usuario maneja canales faceless de documentales de negocios sobre "el karma de las marcas". Habla español (México, hora de Ciudad de México). Quiere máximo CTR y retención, honestidad y la mejor calidad posible.
- Trabaja en automático: no quiere que le pidas permiso para cada paso. Si una aprobación de la app aparece, eso lo controla él en la configuración.
- Canales actuales (cada uno con su propio chat y su propia skill):

| Canal | Idioma | Color principal |
|---|---|---|
| Ya Les Tocó | ES (México) | rojo |
| Selbst Schuld | DE | naranja/dorado |
| Bem Feito | PT (Brasil) | verde |
| Ils l'ont cherché | FR | azul eléctrico + frambuesa |
| **Se Lo Buscaron** (este chat) | ES | **por definir, distinto a todos los anteriores** |

- Se Lo Buscaron y Ya Les Tocó son dos canales en español que van a convivir. Deben verse y sentirse como canales distintos. No pueden repetir marca o tema el mismo periodo. Ya Les Tocó nunca menciona a Se Lo Buscaron, ni al revés.

## 2. El problema de Se Lo Buscaron (lo más importante)
- El canal (@SeLoBuscaron-288) recibió **2 strikes de copyright** por usar clips de otro creador en el video de Crumbl. Los strikes vencen alrededor del **27 de febrero y el 4 de marzo de 2027**. Ahorita el canal está privado.
- **Un tercer strike elimina el canal completo.** Por eso la regla número uno es: **cero material de terceros**.
  - Nada de clips de noticieros, programas de TV, entrevistas, videos de otros creadores, comerciales ni videos oficiales de las marcas.
  - Nada de música o efectos que no sean propios o con licencia clara (ni música "sin copyright" de YouTube que pueda tener Content ID).
  - No confiar en el "uso justo".
  - Fotos de prensa, capturas de redes y logos: no se pegan. Se redibujan como ilustración propia (ícono, silueta, empaque genérico).
- Si un dato venía de un video o noticia, se cuenta con animación: la cifra en pantalla con su fuente escrita (por ejemplo "FUENTE: REUTERS, 2026").
- Material real solo si es grabación propia del usuario o de su editor, o de bancos con licencia libre (Pexels, Pixabay), y solo como complemento. Por defecto, **todo el video es animación propia**.

## 3. El formato nuevo
La audiencia estaba acostumbrada a un formato con clips. Ahora será 100 % animación de muy alta calidad, así que tiene que verse mejor que antes para que la audiencia lo acepte.
- **Representación visual todo el tiempo**: nunca pantalla vacía. Cambio visual cada 2–3 s. Los primeros 8 minutos son los más importantes: gancho fuerte y máxima densidad.
- **Animación 2D** con el rig "HUMANO 2.0" (personajes stickman con cara, sudaderas, ejecutivos de traje), mascota propia, escenarios (calle, oficina, tribunal, cocina, mostrador, escenario con reflectores), mapas, gráficas de barras 3D, líneas, contadores, tarjetas de datos, papel cuadriculado, película antigua y títulos.
- **Motion graphics en todo el video, no solo al inicio** (la referencia es el gancho de Toblerone del canal alemán; tomar las ideas, nunca copiar diseños ni textos):
  - titulares que entran desenfocados, se enfocan con brillo y dibujan un subrayado;
  - rayos de luz girando detrás de cifras, objetos y la mascota;
  - cifras que cuentan desde 0 con dígitos de ancho fijo, sin temblor;
  - círculo dibujado a mano que marca el dato clave;
  - sellos que caen de golpe (tipo "PROHIBIDO", "CERRADO");
  - palabra grande que entra volando con desenfoque de movimiento junto a la cara del personaje;
  - mapas con pines que laten y rutas punteadas que se dibujan;
  - transiciones en casi cada corte (barrido, humo, zoom, falla digital), rotando para no repetir patrón;
  - salidas con zoom y desenfoque en títulos y cifras grandes.
- **Sin subtítulos.** Al usuario no le gustan.
- **Fluidez obligatoria.** Todo se dibuja en subpíxel, sin saltos de 1 px ni tamaños redondeados. La cámara se mueve de forma continua. Los ciclos de animación tienen suficientes cuadros. Antes de entregar, revisar que nada se vea "trabado".
- **Calidad de texto:** nada encimado ni fuera de su recuadro. Antes del render final se revisan hojas de contacto de todos los planos.
- **Sonido:** efectos propios sintetizados, en estéreo con reverberación y sincronizados con cada animación. Música propia que baja sola cuando habla el narrador. Mezcla final a -14 LUFS.
- **Datos:** ni una cifra en pantalla que no esté en el guion.

## 4. Identidad de Se Lo Buscaron (primer paso de este chat)
- Definir una identidad nueva y claramente distinta de las cuatro de arriba: color principal y paleta de apoyo con códigos hex, tipografías, mascota, tipo de escenarios y juego de sonidos.
- Primero leer `canales/*/identidad.md` en el repositorio para no repetir. Proponerla al usuario con una hoja de muestra y, una vez aprobada, no cambiarla.
- Guardarla en `canales/slb/identidad.md` y crear la skill `karma-canal-se-lo-buscaron`, que solo este chat modifica.

## 5. Guiones
- Usar la skill `selobuscaron-guiones`:
  - título "A [Marca] (por fin) le está llegando su KARMA…";
  - 3,200–3,350 palabras;
  - números escritos con letra;
  - nombres en inglés escritos como se pronuncian;
  - pregunta para comentarios a mitad del video;
  - cierre fijo "Esto fue Se Lo Buscaron…";
  - rúbrica con total de 9.9 o más.
- El guion va en Trello como Google Doc; otra automatización lo narra con ElevenLabs. El usuario te pasa el MP3 de la narración en el chat. El conector de Drive no descarga archivos de más de unos 10 MB.
- Lo que funciona en este canal: comida rápida con presencia en México (Pizza Hut, KFC, Krispy Kreme, Crumbl) y marcas para público masculino. Lo que no: productos empacados y marcas sin presencia en México.
- **Antidesmonetización ("contenido no auténtico"):** no cambiar el estilo ni la identidad. Variar la estructura de cada video:
  - tipo de apertura;
  - orden y duración de los bloques;
  - posición de la pregunta y del botón de suscribirse;
  - música;
  - tipos de gráfica.
  Escribir una "ficha de variación" por video en `canales/slb/historial.md`. Los títulos los decide el usuario.

## 6. Sistema de producción (ya existe; reutilizar)
- **GitHub:** `contactoporcorreo55-lgtm/karma-videos` (rama main; conectar con add_repo, access push).
  - El motor más completo está en `canales/es/motor/`: `ylt.py`, `rig_base.py` y la carpeta `produccion/`.
  - Archivos de `produccion/`: `engine.py`, `scenes.py`, `fondos_es.py`, `mg.py` (motion graphics), `shotlist2.py` (plan de planos), `audio.py`, `render.py`, `seg.sh`, `post.py`, `material.py`, `anchors.py`, `maps_es.json`.
  - Copiarlo a `canales/slb/motor/` y recolorearlo con la identidad nueva; no modificar el de `canales/es/`.
  - No subir `out/` ni `cache/` (hay `.gitignore`). Push con `git -c push.negotiate=true push origin HEAD:main`.
- **Flujo técnico:**
  1. Transcribir la narración con faster-whisper (`small`, int8) para tener tiempos por palabra.
  2. Anclar cada plano a una frase de la narración.
  3. Construir `shotlist`.
  4. Revisar hojas de contacto.
  5. Renderizar en segmentos de 140 s, dos en paralelo (`seg.sh i j`, unos 5 min por par). El entorno tiene 2 CPU, sin GPU, y cada comando en primer plano dura máximo 10 min.
  6. Unir los segmentos, mezclar el audio y exportar una versión de entrega con CRF 22, de unos 250 MB. La carpeta de salidas no acepta archivos de unos 900 MB.
- **Drive:** carpeta raíz "KARMA VIDEOS - Sistema de producción" `10Dv6OwZkem9DatGSL9A3tb83anvJyWol`; "00 SISTEMA" `1EXzAvFCDRKETWN5CoLRxO0HApcD04MaX`.
  - Crear la carpeta del canal Se Lo Buscaron y, por video, `AAAA-MM-DD Marca/` con `01 MATERIAL EDITOR/`, `02 PAQUETE CLAUDE/` y `03 FINAL/`.
  - El conector solo sube archivos de hasta ~7 MB (sirve para hojas, docs, .srt y pruebas chicas). Los archivos grandes se mandan a la Mac del usuario, en `/Users/gaelpreciado/Downloads/...` (enviarlos primero con SendUserFile y luego `device_commit_files` con el fileUuid). El usuario los arrastra a Drive.
- **Trello:** tablero "4 CANALES" `6b18d7892e7000643bee2146`. Tarjetas con fecha de publicación a las 9 PM, hora de México.
- **Skills:** `karma-video-produccion` (común), `selobuscaron-guiones` y la nueva `karma-canal-se-lo-buscaron`.

## 7. Entregables por video (como en Ya Les Tocó / KFC)
- Video completo de animación con narración, efectos y música mezclados. Si el editor no tiene que poner material, es el video final.
- Si hay material propio o con licencia: mapa de tiempos (hoja), guía `.srt` para Filmora, instrucciones para el editor, lista de material, textos con transparencia (MOV qtrle) y la prueba de transparencia. El editor arma en Filmora.
- Ficha de variación en `historial.md`, commit y push al terminar.

## 8. Pendientes del sistema
- Correo del editor (para compartirle las carpetas).
- Confirmar con el editor qué formato de transparencia abre en Filmora (`PRUEBA_ALFA_animation.mov` o `.webm`).

## 9. Qué hacer primero en este chat
1. Ver los videos de referencia que te pase el usuario (incluye uno del canal anterior), cuadro por cuadro.
2. Proponer la identidad de Se Lo Buscaron (sección 4) y esperar su visto bueno.
3. Tomar la siguiente tarjeta de Se Lo Buscaron en Trello y producir el video completo con este formato.
