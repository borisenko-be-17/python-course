import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
import museum


# Параметризованный тест для генератора залов с неподобранными предметами
@pytest.mark.parametrize("inventory, expected_halls", [
    ([], ["lobby", "storage"]),
    (["flashlight"], ["storage"]),
    (["flashlight", "artifact"], []),
])
def test_get_halls_with_items(inventory, expected_halls):
    result = museum.get_halls_with_items(museum.ALL_ITEMS, inventory)
    assert result == expected_halls


# Тест для генератора с полным условием (высокий уровень тревоги)
def test_get_high_alarm_halls():
    levels = {"lobby": 1, "storage": 5}
    result = museum.get_high_alarm_halls(levels, threshold=3)
    assert result == ["lobby (норма)", "storage (высокая тревога)"]


# Тест для генератора доступных действий в зале
def test_get_available_actions():
    actions = museum.get_available_actions("lobby", museum.ROUTES, museum.ALL_ITEMS, [])
    assert "go paintings" in actions
    assert "take flashlight" in actions


# Параметризованный тест для генератора предупреждений (высокая тревога)
@pytest.mark.parametrize("alarm, expected_count", [
    (3, 1),
    (4, 1),
    (5, 1),
])
def test_alarm_warnings_high(alarm, expected_count):
    warnings = list(museum.alarm_warnings(alarm))
    assert len(warnings) == expected_count


# Проверка, что генератор предупреждений НЕ срабатывает при низком уровне тревоги
@pytest.mark.parametrize("alarm", [0, 1, 2])
def test_alarm_warnings_low(alarm):
    warnings = list(museum.alarm_warnings(alarm))
    assert warnings == []
