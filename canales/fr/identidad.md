# Identidad visual y sonora — Ils l'ont cherché (FR)

Aprobada por el usuario el 15 de diciembre de 2026, en el primer video (McDonald's). No cambia en los siguientes videos.

## Paleta (principal azul eléctrico, combinado con varios colores como en Selbst Schuld)
Hoja visual: `muestras/Ils_lont_cherche_Estilo.jpg`. Plantillas de escenas: `motor/escenas_fr.html`.
| Color | Uso |
|---|---|
| `#04050D` | Noche / escenario (fondo principal, casi negro) |
| `#0C1440` | Cielo azul noche |
| `#10121C` | Escenario carbón |
| `#4F7DFF` | **Azul eléctrico, color principal**: reflectores, aros, marcos, barras, protagonista |
| `#8FB0FF` | Azul hielo: letreros pequeños, líneas de apoyo |
| `#DCE6FF` | Brillo de reflectores y lámparas |
| `#26D07C` | Verde: dato positivo (+) |
| `#FF3D7F` | Frambuesa: karma, dato negativo (–), precios, directivos |
| `#7B5CFF` | Violeta: bloques 3D isométricos |
| `#3DE0FF` | Cian neón: letreros y carteles neón |
| `#FFE14D` | Limón: resaltados, cifras sobre negro, stickers |
| `#EDE6D6` | Papel crema (capítulos en papel) |
| `#05082A` + líneas `#4F7DFF` al 28 % | Cuadrícula azul |
| `#F4F1FF` | Texto |

## Tipografías (fontsource, convertidas a TTF en `/root/.fonts/`)
- **League Gothic**: texto gigante sobre tomas, cifras, capítulos.
- **Sora** ExtraBold con brillo azul: títulos de escena; Sora Bold espaciado: línea de apoyo; Sora SemiBold: barra de subtítulo y HUD.
- **Playfair Display Italic**: subtítulo de capítulo y citas.
- **Rock Salt**: notas a mano sobre papel y recortes.
(Bebas Neue es de Selbst Schuld, Anton de Bem Feito, Barlow/Caveat Brush de Ya Les Tocó.)

## Formato 2D = motor HUMANO 2.0 recoloreado (`motor/ilc.py`, rig en `motor/rig_base.py`)
- Stickman de perfil, cabeza negra, ojos de punto blanco.
- Protagonista con sudadera azul eléctrico y **bufanda frambuesa** (rasgo propio del canal).
- Directivos y antagonistas en frambuesa; extras gris azulado, desenfocados.
- Ambiente: calle parisina de noche (edificios haussmannianos, Torre Eiffel en silueta), faroles fríos, bruma, partículas, bloom, grano y viñeta fuerte.
- Primer plano (`bust`) con aro azul y líneas neuronales blancas.
- HUD:
  - contador en League Gothic frambuesa con brillo y leyenda espaciada en Sora;
  - letrero abajo a la izquierda con barra azul y punto frambuesa;
  - texto pequeño arriba a la derecha en azul hielo;
  - título de capítulo en League Gothic blanco con brillo azul y subtítulo en Playfair frambuesa.
- Escenas del formato (plantillas en `motor/escenas_fr.html`): escenario con reflectores + mascota, stickman en París de noche, mapa con líneas azules, paneles 3D isométricos violeta, personajes 2D (motor HUMANO) frente a un letrero neón cian, papel crema con tachado y nota a mano, fondo negro con recortes, cuadrícula azul con ventanas, texto gigante sobre toma real.
- Mascota: cabeza negra con aro azul eléctrico, cuerpo azul y bufanda frambuesa.
- Lo que pone el editor (tomas, fotos, recortes) no se recolorea; todo lo que hace Claude usa esta paleta.

## Sonidos (sintetizados, sin bancos ajenos)
- Clic de máquina de escribir en los textos.
- "Ting" de cristal en los datos clave.
- Tom grave en los contadores.
- Golpe grave (sub) en las revelaciones.
- Whoosh suave en los cortes.
- Remate de tres notas de piano descendentes en el cierre.

## Textos fijos
S'ABONNER · COMMENTER · ERREUR NUMÉRO UN / DEUX / TROIS · ILS L'ONT CHERCHÉ. Todo texto en pantalla va en francés.

## Diferencias con los otros canales
- Selbst Schuld (DE): reflectores dorados, mascota con borde naranja.
- Bem Feito (PT): verde menta/lima, Anton + Space Grotesk.
- Ils l'ont cherché: azul eléctrico como principal (con frambuesa, verde, violeta, cian y limón) sobre casi negro, League Gothic + Sora + Playfair, bufanda frambuesa y París de noche.

## Variación (obligatoria)
La identidad no cambia, pero ningún video se arma igual que el anterior: ficha de variación en `historial.md` antes de cada video (apertura, proporción, orden de bloques, capítulos, transiciones, posiciones de comentar/suscribirse, música y tipos de gráfica).

## Personajes: solo 2D con volumen (regla del usuario, 15-dic)
Nada de monitos de palitos de línea (figuras hechas solo con trazos). Todos los personajes son los del motor HUMANO 2.0 (cabeza negra, torso con ropa de color, piernas, aro de luz) o la mascota del escenario. Obreros, clientes y ejecutivos también.
