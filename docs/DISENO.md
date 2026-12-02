# Diseño — proyecto-toon

Documento interno (español). Migrado del `CLAUDE.md` original del proyecto el 2026-12-02. Copia anterior de decisiones también en el Project de claude.ai: `decisiones-proyecto-toon.md`.

## Distribución de la ventana (boceto V2 + decisiones)

Ventana **sin bordes** (`Qt.FramelessWindowHint`), más ancha que alta.

```text
QVBoxLayout (ventana)
├── QHBoxLayout  → [abrir carpeta] [espacio] [minimizar] [cerrar]   ← zona de arrastre
│                                       debajo de cerrar: [botón panel ›]
├── QHBoxLayout
│   ├── QVBoxLayout → [QSlider vertical volumen] [🔈 silenciar]
│   ├── QLabel      → carátula (cuadrada)
│   └── QLabel      → avatar (recuadro reservado, sin función por ahora)
├── QLabel       → nombre de la canción
├── QHBoxLayout  → [0:00] [QSlider progreso] [3:45]
└── QHBoxLayout  → [anterior] [PLAY/PAUSA grande y redondo] [siguiente]
```

| Elemento | Qué hace |
|---|---|
| Abrir carpeta | Selector de carpeta; carga las canciones como lista |
| Minimizar / Cerrar | Minimiza / cierra la app |
| Franja superior | Zona para arrastrar la ventana |
| Volumen | Slider vertical 0–100 |
| Parlante | Clic: silenciar / quitar silencio |
| Carátula | Imagen de la canción o la de "Sin canción" |
| Avatar | Reservado (etapa 3) |
| Nombre | Título de la canción actual |
| Tiempos | Transcurrido y duración total |
| Barra de progreso | Avanza sola; se arrastra para adelantar o retroceder |
| Anterior / Siguiente | Cambia de canción |
| Play / Pausa | Alterna y cambia su ícono |
| Botón panel | Checkable: queda hundido, la flecha se invierte y despliega la lista |

### Panel desplegable de la lista

- Se despliega hacia un lado; recomendado **derecha** (si la ventana está pegada al borde derecho, abrir hacia la izquierda).
- Muestra la lista con la canción actual resaltada; doble clic reproduce esa canción.
- Etapa 3: animación tipo telón de teatro o rollo de película (`QPropertyAnimation`).

## Comportamiento decidido

- Al abrir sin música: carátula básica con el texto "Sin canción" y botones de reproducción desactivados. (Etapa 3: póster estilo años 30.)
- Al terminar una canción: pasa sola a la siguiente.
- Al terminar la última: se pausa y espera una nueva lista.

## Funciones MVP (orden de implementación)

1. Ventana sin bordes con todos los widgets ubicados (sin funcionar)
2. Arrastrar, minimizar y cerrar
3. Abrir carpeta y listar canciones (filtrar archivos de audio, ordenar)
4. Reproducir / pausar (`QMediaPlayer` + `QAudioOutput`)
5. Barra de progreso, nombre y tiempos (`positionChanged`, `durationChanged`)
6. Siguiente / anterior, avance automático (`mediaStatusChanged`) y pausa al final de la lista
7. Volumen y silenciar
8. Panel desplegable con la lista

## Funciones secundarias (después del MVP, en este orden)

1. Carátulas (mutagen)
2. Aleatorio
3. Listas de reproducción
4. Avatar animado
5. Búsqueda
6. Mini-reproductor (por definir qué significa, ya que todo el reproductor es mini)
7. Biblioteca
8. Ecualizador (lo más difícil: QtMultimedia no lo trae)

## Avatar (etapa 3)

- Personaje **original** estilo rubber hose (no copiar personajes existentes).
- Estados: `bailando` (al reproducir: mueve la cabeza, salen notas musicales), `esperando` / `impaciente` (en pausa).
- Animación cuadro a cuadro en Krita u OpenToonz; secuencias PNG transparentes, ~12 fps.
- Código: `QLabel` + `QTimer`, cambio de estado conectado a `playbackStateChanged`.
- Mientras tanto, usar un marcador temporal para no frenar el código.
