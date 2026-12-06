# AGENTS.md — proyecto-toon

Reproductor de música **mini** al estilo de los reproductores de escritorio clásicos, hecho con Python + PySide6. Estética final: caricatura de los años 30 («rubber hose») con un avatar animado **original**. Proyecto personal para aprender y para el portafolio.

Sigue también la metodología del workspace (`../../AGENTS.md`). Diseño detallado y decisiones de interfaz: `docs/DISENO.md`.

## Cómo ayudar en este proyecto

- Mentor senior: primero planear y explicar, luego guiar. **El usuario escribe el código**; dar pasos, explicaciones, pistas y fragmentos cortos solo si los pide o se atasca.
- **Una función a la vez**; cada avance pequeño termina con una propuesta de commit (Conventional Commits, inglés).
- Revisar el código, señalar errores y explicar el porqué.

## Etapas (no saltarse ninguna)

1. **Boceto**: dónde va cada cosa y qué hace. ✅
2. **Que funcione**: prototipo con widgets por defecto, sin estilos. ← etapa actual (MVP pasos 1–2 hechos; paso 3 a medias: falta el botón «Abrir»)
3. **Que se vea bonito**: diseño propio, íconos, estética años 30, avatar.

**No proponer estilos, QSS ni animaciones hasta terminar la etapa 2.**

## Stack

Python ≥ 3.12 · PySide6 (QtWidgets, QtMultimedia) · uv · Ruff · pytest. Más adelante: `mutagen` (carátulas), solo cuando se llegue a esa función.

## Comandos (fish)

```fish
uv sync                     # crea .venv e instala PySide6 (requiere aprobación; descarga grande)
uv run proyecto-toon        # abre el reproductor
uv run pytest
uv run ruff check; and uv run ruff format
```

## Arquitectura

```text
src/toon_player/
├── app.py      # entry point: QApplication + MainWindow
├── window.py   # lo que se ve: ventana sin bordes y widgets
└── player.py   # lo que hace: QMediaPlayer, lista, siguiente/anterior
assets/         # imágenes (carátula por defecto, íconos, avatar)
tests/
```

Regla: `player.py` **no importa nada de `window.py`**. La ventana usa al reproductor (métodos y señales); en la etapa 3 solo se toca la parte visual.

`player.py` sí usa QtMultimedia; las partes de lógica pura (filtrar y ordenar archivos de audio, calcular siguiente/anterior, formatear tiempos) conviene escribirlas como funciones sin Qt para poder probarlas con pytest.

## Notas técnicas (Linux)

- **Wayland**: `move()` no mueve ventanas de nivel superior. Para arrastrar la ventana sin bordes usar `self.windowHandle().startSystemMove()` en `mousePressEvent`. En X11 funciona el método clásico con `move()`.
- En Wayland, `WindowStaysOnTopHint` puede no respetarse según el compositor.
- Tareas pesadas (escanear carpetas grandes) en un hilo aparte (`QThreadPool`) para no congelar la interfaz.

## Criterios específicos

- Código e identificadores en inglés (convención del workspace).
- Errores mostrados al usuario con mensajes claros; nunca rutas absolutas del usuario en el código.
