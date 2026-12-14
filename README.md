# karma-videos

Sistema de producción de los canales KARMA (documentales de negocios sobre el karma de las marcas).

| Idioma | Canal |
|---|---|
| ES (México) | Ya Les Tocó |
| DE | Selbst Schuld |
| FR | Ils l'ont cherché |
| PT (Brasil) | Bem Feito |

## Estructura
- `plantillas/` — escenas de animación reutilizables (contadores, mapas, comparaciones, línea de tiempo, bloques 3D, papel, cuadrícula, texto sobre toma).
- `canales/<idioma>/` — identidad de cada canal: paleta, tipografías, mascota, textos fijos (botones, cierre).
- `sonidos/` — lista y origen de los efectos de sonido por canal (los archivos pesados viven en Google Drive).
- `herramientas/` — scripts: tiempos de la narración, render, paquete para el editor.

El proceso completo está en la skill `karma-video-produccion`.
El material pesado (videos, fotos, audio) vive en Google Drive, carpeta "KARMA VIDEOS - Sistema de producción".
