import json

def save_game(filename, hall, alarm, inventory, found_items, visited):
    data = {
        "hall": hall,
        "alarm": alarm,
        "inventory": list(inventory),
        "found_items": list(found_items),
        "visited": list(visited)
    }
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def load_game(filename):
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data
