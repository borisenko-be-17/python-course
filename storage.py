import json

class SaveManager:
    #запоминает имя файла сохранения
    def __init__(self, filename="museum_save.json"):
        self.filename = filename

    #сохраняет состояние игры в json
    def save(self, game):
        data = {
            "hall": game.player.hall,
            "alarm": game.alarm,
            "inventory": game.player.inventory,
            "found_items": game.player.found_items,
            "visited": list(game.player.visited),
        }
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    #загружает словарь данных из json
    def load(self):
        with open(self.filename, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data