import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
import museum

# @запускает один и тот же тест несколько раз подряд с разными входными данными
#проверяем генератор залов с неподобранными предметами для 3 вариантов рюкзака:
#рюкзак пуст-лежат оба предмета; есть фонарик-остался артефакт; всё собрано-пусто
@pytest.mark.parametrize("inventory, expected_halls", [
    ([], ["lobby", "storage"]),
    (["flashlight"], ["storage"]),
    (["flashlight", "artifact"], []),
])
def test_get_halls_with_items(inventory, expected_halls):
    result = museum.get_halls_with_items(museum.ALL_ITEMS, inventory)
    assert result == expected_halls

def test_get_high_alarm_halls():
    levels = {"lobby": 1, "storage": 5}
    result = museum.get_high_alarm_halls(levels, threshold=3)
    assert result == ["lobby (норма)", "storage (высокая тревога)"]

# Проверяем генератор доступных команд в лобби (куда можно пойти и что можно взять)
def test_get_available_actions():
    actions = museum.get_available_actions("lobby", museum.ROUTES, museum.ALL_ITEMS, [])
    assert "go paintings" in actions
    assert "take flashlight" in actions

# @запускает один и тот же тест несколько раз подряд с разными входными данными
#проверяем функцию-генератор (yield): при высокой тревоге (3, 4, 5) выдает 1 предупреждение
@pytest.mark.parametrize("alarm, expected_count", [
    (3, 1),
    (4, 1),
    (5, 1),
])
def test_alarm_warnings_high(alarm, expected_count):
    warnings = list(museum.alarm_warnings(alarm))
    assert len(warnings) == expected_count

# @запускает один и тот же тест несколько раз подряд с разными входными данными
#проверяем, что при низкой тревоге (0, 1, 2) генератор предупреждений не срабатывает (пустой список)
@pytest.mark.parametrize("alarm", [0, 1, 2])
def test_alarm_warnings_low(alarm):
    warnings = list(museum.alarm_warnings(alarm))
    assert warnings == []