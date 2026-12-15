"""What the user sees: the frameless main window and its widgets.

Must not contain playback logic; it talks to player.py through signals/methods.
"""

from pathlib import Path

from PySide6.QtCore import QSettings, Qt, QUrl
from PySide6.QtGui import QMouseEvent
from PySide6.QtWidgets import QFileDialog, QLabel, QListWidget, QSlider, QWidget

from toon_player.player import (
    Player,
    click_to_position,
    find_audio_files,
    format_time,
)
from toon_player.widgets import (
    ACCENT,
    DAMAGED_ROLE,
    WOOD,
    ClickableSlider,
    ElidedLabel,
    SongDelegate,
    SvgPicture,
    ToonButton,
)

# The artwork has a fixed size, so widgets are placed by coordinates over it
CLOSED_SIZE = (362, 492)
OPEN_SIZE = (674, 492)
PANEL_X = 330


class MainWindow(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.player = Player()
        self.setWindowFlag(Qt.WindowType.FramelessWindowHint)
        # The window is a transparent rectangle; only the TV drawn on it is visible
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setWindowTitle("Toon Player")
        self.setFixedSize(*CLOSED_SIZE)
        self.settings = QSettings()

        # Created first so it stays behind the TV body
        self.build_playlist_panel()
        self.body = SvgPicture("body.svg", self)
        self.build_top_bar()
        self.build_screen()
        self.build_controls()
        self.name_widgets()
        self.connect_signals()
        self.set_controls_enabled(False)
        # Otherwise the first button starts with a focus ring
        self.setFocus()
        self.restore_folder()

    def build_playlist_panel(self) -> None:
        self.panel = SvgPicture("playlist.svg", self)
        self.panel.move(PANEL_X, 0)
        self.panel.setVisible(False)
        self.playlist_title = QLabel("CARTELERA", self.panel)
        self.playlist_title.setGeometry(38, 146, 200, 30)
        self.playlist_header = QLabel("LISTA", self.panel)
        self.playlist_header.setGeometry(54, 198, 100, 20)
        self.playlist_state = QLabel("", self.panel)
        self.playlist_state.setGeometry(174, 198, 120, 20)
        self.playlist_state.setAlignment(
            Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
        )
        self.song_list = QListWidget(self.panel)
        self.song_list.setGeometry(48, 228, 252, 196)
        self.song_list.setMouseTracking(True)
        self.song_list.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )
        self.song_list.setVerticalScrollMode(QListWidget.ScrollMode.ScrollPerPixel)
        self.song_delegate = SongDelegate(self.song_list)
        self.song_list.setItemDelegate(self.song_delegate)
        self.playlist_count = QLabel("0 canciones", self.panel)
        self.playlist_count.setGeometry(38, 444, 200, 24)

    def build_top_bar(self) -> None:
        self.open_button = ToonButton("open", "Abrir carpeta", self, ACCENT)
        self.open_button.move(28, 42)
        self.minimize_button = ToonButton("minimize", "Minimizar", self)
        self.minimize_button.move(250, 42)
        self.panel_button = ToonButton("panel_open", "Mostrar lista", self, ACCENT)
        self.panel_button.setCheckable(True)
        self.panel_button.move(280, 42)
        self.close_button = ToonButton("close", "Cerrar", self)
        self.close_button.move(310, 42)

    def build_screen(self) -> None:
        self.volume_slider = QSlider(Qt.Orientation.Vertical, self)
        self.volume_slider.setRange(0, 100)
        self.volume_slider.setValue(100)
        self.volume_slider.setGeometry(60, 104, 25, 154)
        self.mute_button = ToonButton("volume", "Silenciar", self, ACCENT, 20)
        self.mute_button.move(50, 264)
        # v1.1: the animated avatar takes this place
        self.screen = SvgPicture("screen.svg", self, radius=22)
        self.screen.move(119, 112)
        self.song_label = ElidedLabel("Sin canción", self)
        self.song_label.setGeometry(48, 332, 268, 24)

    def build_controls(self) -> None:
        self.elapsed_label = QLabel("0:00", self)
        self.elapsed_label.setGeometry(36, 364, 40, 22)
        self.progress_slider = ClickableSlider(Qt.Orientation.Horizontal, self)
        self.progress_slider.setGeometry(76, 363, 212, 24)
        self.duration_label = QLabel("0:00", self)
        self.duration_label.setGeometry(288, 364, 40, 22)
        self.duration_label.setAlignment(
            Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
        )
        self.previous_button = ToonButton("previous", "Anterior", self, radius=20)
        self.previous_button.move(93, 418)
        self.play_button = ToonButton("play", "Reproducir", self, WOOD, 25, 4)
        self.play_button.move(155, 413)
        self.next_button = ToonButton("next", "Siguiente", self, radius=20)
        self.next_button.move(227, 418)

    def name_widgets(self) -> None:
        """Give each styled widget the name that style.qss uses to find it."""
        for name in (
            "song_label",
            "elapsed_label",
            "duration_label",
            "progress_slider",
            "volume_slider",
            "playlist_title",
            "playlist_header",
            "playlist_state",
            "playlist_count",
            "song_list",
        ):
            getattr(self, name).setObjectName(name)
        self.progress_slider.setAccessibleName("Progreso")
        self.volume_slider.setAccessibleName("Volumen")

    def connect_signals(self) -> None:
        self.close_button.clicked.connect(self.close)
        self.minimize_button.clicked.connect(self.showMinimized)
        self.open_button.clicked.connect(self.open_folder)
        self.play_button.clicked.connect(self.toggle_play)
        self.player.media_player.durationChanged.connect(self.update_duration)
        self.player.media_player.positionChanged.connect(self.update_position)
        self.progress_slider.sliderReleased.connect(self.seek_to_slider)
        self.progress_slider.bar_clicked.connect(self.seek_to_click)
        self.player.media_player.playbackStateChanged.connect(self.update_play_button)
        self.next_button.clicked.connect(self.next_song)
        self.previous_button.clicked.connect(self.previous_song)
        self.player.media_player.sourceChanged.connect(self.update_song_label)
        self.volume_slider.valueChanged.connect(self.player.set_volume)
        self.mute_button.clicked.connect(self.player.toggle_mute)
        self.player.audio_output.mutedChanged.connect(self.update_mute_button)
        self.player.media_player.errorOccurred.connect(self.mark_damaged_song)
        self.panel_button.toggled.connect(self.toggle_panel)
        self.song_list.itemDoubleClicked.connect(self.play_selected_song)

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self.windowHandle().startSystemMove()

    def open_folder(self) -> None:
        folder = QFileDialog.getExistingDirectory(self, "Elige una carpeta")
        if not folder:
            return
        if self.load_folder(Path(folder)):
            self.settings.setValue("music_folder", folder)

    def load_folder(self, folder: Path) -> bool:
        try:
            songs = find_audio_files(folder)
        except OSError:
            self.song_label.setText("Error al cargar la carpeta")
            return False
        self.song_list.clear()
        for song in songs:
            self.song_list.addItem(song.stem)
        self.player.load(songs)
        if songs:
            self.song_label.setText(songs[0].stem)
            self.highlight_current_song()
        else:
            self.song_label.setText("No tienes canciones")
        count = len(songs)
        self.playlist_count.setText("1 canción" if count == 1 else f"{count} canciones")
        self.set_controls_enabled(bool(songs))
        return True

    def restore_folder(self) -> None:
        saved = self.settings.value("music_folder")
        if not saved:
            return
        folder = Path(saved)
        if folder.is_dir():
            self.load_folder(folder)

    def set_controls_enabled(self, enabled: bool) -> None:
        self.play_button.setEnabled(enabled)
        self.previous_button.setEnabled(enabled)
        self.next_button.setEnabled(enabled)
        self.progress_slider.setEnabled(enabled)

    def highlight_current_song(self) -> None:
        self.song_delegate.current_row = self.player.current_index
        self.song_list.setCurrentRow(self.player.current_index)
        self.song_list.viewport().update()

    def toggle_play(self) -> None:
        self.player.toggle_play()

    def next_song(self) -> None:
        self.player.next()

    def previous_song(self) -> None:
        self.player.previous()

    def update_song_label(self, source: QUrl) -> None:
        self.song_label.setText(Path(source.toLocalFile()).stem)
        self.highlight_current_song()

    def mark_damaged_song(self) -> None:
        item = self.song_list.item(self.player.current_index)
        if item is None:
            return
        item.setData(DAMAGED_ROLE, True)
        item.setToolTip("No se puede reproducir")
        self.song_label.setText(f"No se puede reproducir: {item.text()}")

    def update_duration(self, duration: int) -> None:
        self.duration_label.setText(format_time(duration))
        self.progress_slider.setRange(0, duration)

    def update_position(self, position: int) -> None:
        if not self.progress_slider.isSliderDown():
            self.elapsed_label.setText(format_time(position))
            self.progress_slider.setValue(position)

    def seek_to_slider(self) -> None:
        self.player.seek(self.progress_slider.value())

    def seek_to_click(self, x: int, width: int) -> None:
        duration = self.progress_slider.maximum()
        self.player.seek(click_to_position(x, width, duration))

    def update_play_button(self) -> None:
        if self.player.is_playing():
            self.play_button.set_icon("pause", "Pausar")
            self.playlist_state.setText("● SONANDO")
        else:
            self.play_button.set_icon("play", "Reproducir")
            self.playlist_state.setText("")

    def update_mute_button(self, muted: bool) -> None:
        if muted:
            self.mute_button.set_icon("muted", "Quitar silencio")
        else:
            self.mute_button.set_icon("volume", "Silenciar")

    def toggle_panel(self, opened: bool) -> None:
        self.panel.setVisible(opened)
        if opened:
            self.setFixedSize(*OPEN_SIZE)
            self.panel_button.set_icon("panel_close", "Ocultar lista")
        else:
            self.setFixedSize(*CLOSED_SIZE)
            self.panel_button.set_icon("panel_open", "Mostrar lista")

    def play_selected_song(self) -> None:
        self.player.play_index(self.song_list.currentRow())
