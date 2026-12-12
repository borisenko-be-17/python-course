import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import json
import pytest
import storage

# @запускает один и тот же тест несколько раз подряд с разными входными данными
#параметризованный тест сохранения и загрузки для разных уровней тревоги (0, 2, 4)
# tmp_path-встроенная фикстура PyTest: создает временную папку на время теста, чтобы не трогать реальный файл игры
@pytest.mark.parametrize("alarm_level", [0, 2, 4])
def test_save_and_load_game(tmp_path, alarm_level):
    save_file = tmp_path / "test_save.json"

    #сохраняем тестовое состояние игры во временный файл
    storage.save_game(
        save_file,
        hall="archeo",
        alarm=alarm_level,
        inventory=["flashlight"],
        found_items=["flashlight"],
        visited={"lobby", "paintings", "archeo"}
    )

    #загружаем данные обратно и сверяем все поля
    loaded = storage.load_game(save_file)

    assert loaded["hall"] == "archeo"
    assert loaded["alarm"] == alarm_level
    assert loaded["inventory"] == ["flashlight"]
    assert set(loaded["visited"]) == {"lobby", "paintings", "archeo"}

#проверяем, что при чтении битого JSON-файла выбрасывается ошибка json.JSONDecodeError
def test_load_corrupted_file(tmp_path):
    bad_file = tmp_path / "broken.json"
    bad_file.write_text("{broken_json: 123", encoding="utf-8")

    with pytest.raises(json.JSONDecodeError):
        storage.load_game(bad_file)
