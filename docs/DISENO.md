# Diseño — proyecto-toon

Documento interno (español). Migrado del `CLAUDE.md` original del proyecto el 2026-12-02. Copia anterior de decisiones también en el Project de claude.ai: `decisiones-proyecto-toon.md`.

## Distribución de la ventana (boceto V2 + decisiones)

Aspecto final: `mockup-v1.png` (el personaje del mockup es de la v1.1). Paleta: `toon-player.gpl`.

Ventana **sin bordes** (`Qt.FramelessWindowHint`), más ancha que alta.

```text
QVBoxLayout (ventana)
├── QHBoxLayout  → [abrir carpeta] [espacio] [minimizar] [cerrar]   ← zona de arrastre
│                                       debajo de cerrar: [botón panel ›]
├── QHBoxLayout
│   ├── QVBoxLayout → [QSlider vertical volumen] [🔈 silenciar]
│   └── QLabel      → pantalla (v1.0: ilustración fija; v1.1: avatar)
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
| Pantalla | v1.0: ilustración fija. v1.1: avatar animado en el mismo hueco |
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

- Al abrir sin música: ilustración fija en la pantalla, texto "Sin canción" y botones de reproducción desactivados.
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

## Funciones secundarias (desde la v1.1, en este orden)

1. Avatar animado
2. Carátulas (mutagen); por definir cómo conviven con el avatar en la pantalla
3. Aleatorio
4. Listas de reproducción
5. Búsqueda
6. Mini-reproductor (por definir qué significa, ya que todo el reproductor es mini)
7. Biblioteca
8. Ecualizador (lo más difícil: QtMultimedia no lo trae)

## Avatar (v1.1)

- Personaje **original** estilo rubber hose (no copiar personajes existentes).
- Estados: `bailando` (al reproducir: mueve la cabeza, salen notas musicales), `esperando` / `impaciente` (en pausa).
- Animación cuadro a cuadro en Krita u OpenToonz; secuencias PNG transparentes, ~12 fps.
- Código: `QLabel` + `QTimer`, cambio de estado conectado a `playbackStateChanged`.
- En la v1.0, su hueco lo ocupa la ilustración fija de la pantalla.
