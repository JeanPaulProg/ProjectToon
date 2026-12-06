from toon_player.player import find_audio_files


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
