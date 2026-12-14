#Здесь проверяем класс SaveManager с использованием изолированной временной папки tmp_path,
#а также ошибки при отсутствии файла и битом JSON через pytest.raises

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import json
import pytest
from storage import SaveManager
from game import MuseumGame

#проверяет сохранение и загрузку прогресса через временный файл
def test_save_and_load_game(tmp_path):
    save_file = tmp_path / "test_save.json"
    manager = SaveManager(str(save_file))

    game = MuseumGame(save_manager=manager)
    game.player.move_to("paintings")
    game.player.add_item("flashlight")
    game.raise_alarm(2)

    manager.save(game)
    assert save_file.exists()

    #загружаем в новый экземпляр игры
    new_game = MuseumGame(save_manager=manager)
    new_game.load_progress()

    assert new_game.player.hall == "paintings"
    assert new_game.alarm == 2
    assert "flashlight" in new_game.player.inventory
    assert "paintings" in new_game.player.visited
    #проверяем, что подобранный фонарик исчез из лобби
    assert not new_game.halls["lobby"].has_item("flashlight")

#проверяет выброс ошибки при отсутствии файла сохранения
def test_load_missing_file(tmp_path):
    manager = SaveManager(str(tmp_path / "non_existent.json"))
    with pytest.raises(FileNotFoundError):
        manager.load()

#проверяет выброс ошибки при поврежденном json
def test_load_corrupted_json(tmp_path):
    bad_file = tmp_path / "broken.json"
    bad_file.write_text("{broken_json: 123", encoding="utf-8")

    manager = SaveManager(str(bad_file))
    with pytest.raises(json.JSONDecodeError):
        manager.load()

