import wave

import pytest
from PySide6.QtCore import QPoint, QSettings, Qt
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication, QFileDialog

from toon_player.app import apply_style
from toon_player.player import find_audio_files
from toon_player.widgets import ASSETS, load_svg
from toon_player.window import CLOSED_SIZE, OPEN_SIZE, MainWindow


@pytest.fixture(scope="session")
def app():
    app = QApplication.instance() or QApplication([])
    app.setOrganizationName("ToonPlayer")
    app.setApplicationName("ToonPlayer")
    apply_style(app)
    return app


@pytest.fixture
def window(app):
    QSettings().clear()
    window = MainWindow()
    window.show()
    yield window
    window.close()


def wait_until(condition, timeout_ms=3000):
    """Let Qt work until condition() is true; return whether it happened in time."""
    for _ in range(timeout_ms // 20):
        if condition():
            return True
        QTest.qWait(20)
    return condition()


def open_folder(window, folder, monkeypatch):
    monkeypatch.setattr(QFileDialog, "getExistingDirectory", lambda *args: str(folder))
    window.open_folder()


@pytest.mark.parametrize(
    "name", [str(path.relative_to(ASSETS)) for path in ASSETS.rglob("*.svg")]
)
def test_artwork_is_valid(app, name):
    assert load_svg(name).isValid()


def test_controls_are_disabled_until_a_folder_has_songs(window, tmp_path, monkeypatch):
    assert not window.play_button.isEnabled()

    open_folder(window, tmp_path, monkeypatch)
    assert not window.play_button.isEnabled()

    (tmp_path / "song.mp3").touch()
    open_folder(window, tmp_path, monkeypatch)
    assert window.play_button.isEnabled()
    assert window.next_button.isEnabled()
    assert window.playlist_count.text() == "1 canción"


def test_long_name_is_cut_and_does_not_resize_the_window(window, tmp_path, monkeypatch):
    name = "a very long song name " * 5 + "end"
    (tmp_path / f"{name}.mp3").touch()

    open_folder(window, tmp_path, monkeypatch)

    assert window.song_label.text() == name
    assert window.song_label.visible_text().endswith("…")
    assert (window.width(), window.height()) == CLOSED_SIZE


def test_panel_button_opens_and_closes_the_list(window):
    window.panel_button.click()
    assert window.panel.isVisible()
    assert (window.width(), window.height()) == OPEN_SIZE

    window.panel_button.click()
    assert not window.panel.isVisible()
    assert (window.width(), window.height()) == CLOSED_SIZE


@pytest.mark.parametrize("playing", [True, False])
def test_click_on_the_bar_seeks_there(window, tmp_path, monkeypatch, playing):
    with wave.open(str(tmp_path / "song.wav"), "w") as song:
        song.setnchannels(1)
        song.setsampwidth(2)
        song.setframerate(8000)
        song.writeframes(bytes(2 * 8000 * 60))
    open_folder(window, tmp_path, monkeypatch)
    media_player = window.player.media_player
    assert wait_until(lambda: media_player.duration() > 0)
    if playing:
        window.play_button.click()

    slider = window.progress_slider
    middle = QPoint(slider.width() // 2, slider.height() // 2)
    QTest.mouseClick(slider, Qt.MouseButton.LeftButton, pos=middle)

    assert wait_until(lambda: slider.value() >= 29_000)
    assert media_player.position() == pytest.approx(30_000, abs=1_500)
    media_player.stop()


def test_chosen_folder_is_saved(window, tmp_path, monkeypatch):
    open_folder(window, tmp_path, monkeypatch)

    assert QSettings().value("music_folder") == str(tmp_path)


def test_canceling_the_dialog_keeps_the_saved_folder(window, tmp_path, monkeypatch):
    open_folder(window, tmp_path, monkeypatch)
    open_folder(window, "", monkeypatch)

    assert QSettings().value("music_folder") == str(tmp_path)


def test_tests_do_not_use_the_real_settings(app):
    assert "toon-player-tests-" in QSettings().fileName()


def test_saved_folder_is_loaded_on_start_without_playing(window, tmp_path):
    (tmp_path / "song.mp3").touch()
    QSettings().setValue("music_folder", str(tmp_path))

    restarted = MainWindow()

    assert restarted.song_label.text() == "song"
    assert restarted.play_button.isEnabled()
    assert not restarted.player.is_playing()


def test_starts_empty_the_first_time(window):
    assert MainWindow().song_label.text() == "Sin canción"


def test_missing_folder_starts_empty_and_is_not_forgotten(window, tmp_path):
    missing = str(tmp_path / "unplugged")
    QSettings().setValue("music_folder", missing)

    assert MainWindow().song_label.text() == "Sin canción"
    assert QSettings().value("music_folder") == missing


def make_unreadable(folder, monkeypatch):
    """Make reading folder fail, as chmod 000 does on Linux (it does not on Windows)."""

    def find_or_fail(path):
        if path == folder:
            raise PermissionError(f"cannot read {path}")
        return find_audio_files(path)

    monkeypatch.setattr("toon_player.window.find_audio_files", find_or_fail)


def test_unreadable_folder_keeps_the_saved_folder_and_list(
    window, tmp_path, monkeypatch
):
    music = tmp_path / "music"
    music.mkdir()
    (music / "song.mp3").touch()
    locked = tmp_path / "locked"
    locked.mkdir()
    make_unreadable(locked, monkeypatch)
    open_folder(window, music, monkeypatch)

    open_folder(window, locked, monkeypatch)

    assert window.song_label.text() == "Error al cargar la carpeta"
    assert window.song_list.count() == 1
    assert QSettings().value("music_folder") == str(music)


def test_unreadable_saved_folder_does_not_stop_the_app(window, tmp_path, monkeypatch):
    make_unreadable(tmp_path, monkeypatch)
    QSettings().setValue("music_folder", str(tmp_path))

    assert MainWindow().song_label.text() == "Error al cargar la carpeta"
