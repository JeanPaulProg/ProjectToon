import pytest

from toon_player.player import find_audio_files, format_time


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
