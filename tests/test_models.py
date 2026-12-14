#Здесь мы проверяем все требования из задания: магический метод __str__,
#полиморфизм (Hall.enter vs AlarmHall.enter) с параметризацией, инкапсуляцию уровня тревоги и инвентаря
#(@property, ограничение максимума, pytest.raises), а также генераторы.

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from models import Item, Hall, AlarmHall, Player
from game import MuseumGame

#фикстура для создания чистого объекта игры
@pytest.fixture
def game():
    return MuseumGame()

#фикстура для создания игрока
@pytest.fixture
def player():
    return Player("lobby")

#проверяет строковое представление объектов (__str__)
def test_str_methods():
    item = Item("flashlight", "фонарик (flashlight)")
    hall = Hall("lobby", "Описание лобби", ["paintings"])
    assert str(item) == "фонарик (flashlight)"
    assert "lobby" in str(hall)
    assert "Описание лобби" in str(hall)

#проверяет полиморфизм и параметризацию входа в разные залы
@pytest.mark.parametrize("hall_obj, expected_alarm", [
    (Hall("paintings", "Зал живописи", ["lobby"]), 0),
    (AlarmHall("archeo", "Зал археологии", ["paintings"], alarm_increase=1), 1),
    (AlarmHall("storage", "Хранилище", ["archeo"], alarm_increase=2), 2),
])
def test_hall_enter_polymorphism(game, player, hall_obj, expected_alarm):
    hall_obj.enter(player, game)
    assert player.hall == hall_obj.name
    assert game.alarm == expected_alarm

#проверяет инкапсуляцию уровня тревоги и ограничение максимумом
def test_alarm_encapsulation_and_limit(game):
    assert game.alarm == 0
    #нельзя изменить защищенный атрибут через свойство напрямую
    with pytest.raises(AttributeError):
        game.alarm = 3

    #нельзя передать отрицательное или нулевое значение
    with pytest.raises(ValueError):
        game.raise_alarm(0)

    #проверяем ограничение максимумом (MAX_ALARM = 5)
    game.raise_alarm(3)
    assert game.alarm == 3
    game.raise_alarm(10)
    assert game.alarm == 5

#проверяет инкапсуляцию инвентаря игрока
def test_player_inventory_encapsulation(player):
    player.add_item("flashlight")
    assert player.has_item("flashlight")

    #попытка изменить полученный список извне не ломает _inventory
    inv_copy = player.inventory
    inv_copy.append("hacked_item")
    assert not player.has_item("hacked_item")

#проверяет работу фонарика и исключение при его отсутствии
def test_player_flashlight(player):
    with pytest.raises(ValueError):
        player.toggle_flashlight()

    player.add_item("flashlight")
    assert player.toggle_flashlight() is True
    assert player.toggle_flashlight() is False

#проверяет генераторы списков в классе игры
def test_game_generators(game):
    assert game.get_halls_with_items() == ["lobby", "storage"]
    game.halls["lobby"].remove_item("flashlight")
    assert game.get_halls_with_items() == ["storage"]

    high_alarm = game.get_high_alarm_halls(threshold=3)
    assert "lobby (норма)" in high_alarm
    assert "storage (высокая тревога)" in high_alarm

#проверяет генератор предупреждений (yield)
@pytest.mark.parametrize("alarm_val, expected_count", [
    (0, 0),
    (2, 0),
    (3, 1),
    (4, 1),
])
def test_alarm_warnings_generator(game, alarm_val, expected_count):
    if alarm_val > 0:
        game.raise_alarm(alarm_val)
    warnings = list(game.alarm_warnings())
    assert len(warnings) == expected_count
