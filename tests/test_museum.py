import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import museum
def test_visit ():
    visited = set()
    museum.visit (visited, "lobby")
    museum.visit (visited, "lobby")
    assert "lobby" in visited
    assert len (visited) == 1



def test_count_visited():
    visited = {"lobby", "paintings"}
    assert museum.count_visited (visited) == 2

def test_describe():
    assert museum.describe ("lobby") == "Вы в лобби (lobby). Свет горит только тут. Пути: paintings (зал живописи), sculptures (зал скульптур), backdoor (служебный выход)"
    assert museum.describe ("unknown") == "Такого зала не существует"



def test_not_visited():
    visited = set ()
    museum.visit (visited, "lobby")
    museum.visit (visited, "backdoor")
    museum.visit (visited, "paintings")
    assert museum.get_not_visited (museum.HALLS, visited) == ["sculptures", "archeo", "storage"]
