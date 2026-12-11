import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import json
import pytest
import storage


# Параметризованный тест сохранения и загрузки для разных уровней тревоги
@pytest.mark.parametrize("alarm_level", [0, 2, 4])
def test_save_and_load_game(tmp_path, alarm_level):
    save_file = tmp_path / "test_save.json"

    storage.save_game(
        save_file,
        hall="archeo",
        alarm=alarm_level,
        inventory=["flashlight"],
        found_items=["flashlight"],
        visited={"lobby", "paintings", "archeo"}
    )

    loaded = storage.load_game(save_file)

    assert loaded["hall"] == "archeo"
    assert loaded["alarm"] == alarm_level
    assert loaded["inventory"] == ["flashlight"]
    assert set(loaded["visited"]) == {"lobby", "paintings", "archeo"}


# Проверка исключения при попытке загрузить битый JSON-файл
def test_load_corrupted_file(tmp_path):
    bad_file = tmp_path / "broken.json"
    bad_file.write_text("{broken_json: 123", encoding="utf-8")

    with pytest.raises(json.JSONDecodeError):
        storage.load_game(bad_file)
