import pytest

from toon_player.player import (
    click_to_position,
    find_audio_files,
    format_time,
    next_index,
    previous_index,
    slider_to_volume,
)


def test_find_audio_files_filters_and_sorts(tmp_path):
    # 1. Preparar: una carpeta con archivos de audio, uno que no lo es y una subcarpeta
    names = {"b.mp3", "a.FLAC", "notas.txt"}
    for name in names:
        (tmp_path / name).touch()
    (tmp_path / "carpeta").mkdir()

    # 2. Actuar: llamar a la función que queremos probar
    result = find_audio_files(tmp_path)

    # 3. Comprobar: solo los audios, ordenados
    assert result == [tmp_path / "a.FLAC", tmp_path / "b.mp3"]


def test_find_audio_files_ignores_folder_with_audio_extension(tmp_path):
    (tmp_path / "album.mp3").mkdir()
    (tmp_path / "song.mp3").touch()

    result = find_audio_files(tmp_path)

    assert result == [tmp_path / "song.mp3"]


@pytest.mark.parametrize(
    ("ms", "expected"),
    [
        (0, "0:00"),
        (5000, "0:05"),
        (65000, "1:05"),
        (600000, "10:00"),
        (999, "0:00"),
    ],
)
def test_format_time(ms, expected):
    assert format_time(ms) == expected


@pytest.mark.parametrize(
    ("current", "count", "expected"),
    [
        (0, 3, 1),
        (1, 3, 2),
        (2, 3, None),  # last song: there is no next one
        (0, 1, None),  # a single song
        (0, 0, None),  # empty list
    ],
)
def test_next_index(current, count, expected):
    assert next_index(current, count) == expected


@pytest.mark.parametrize(
    ("current", "expected"),
    [
        (2, 1),
        (1, 0),
        (0, 0),  # first song: stays on the first one
    ],
)
def test_previous_index(current, expected):
    assert previous_index(current) == expected


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (0, 0.0),  # silent
        (50, 0.5),
        (100, 1.0),  # full volume
    ],
)
def test_slider_to_volume(value, expected):
    assert slider_to_volume(value) == expected


@pytest.mark.parametrize(
    ("x", "duration", "expected"),
    [
        (0, 60_000, 0),
        (50, 60_000, 15_000),
        (200, 60_000, 60_000),
        (-5, 60_000, 0),
        (250, 60_000, 60_000),
        (50, 0, 0),
    ],
)
def test_click_to_position(x, duration, expected):
    assert click_to_position(x, 200, duration) == expected
