import json

def save_game(filename, hall, alarm, inventory, found_items, visited):
    #собираем все переменные игрока в один общий словарь
    data = {
        "hall": hall,
        "alarm": alarm,
        "inventory": list(inventory),
        "found_items": list(found_items),
        "visited": list(visited) #множество set переводим в list, т.к. JSON не знает множества (set)
    }
    #Открываем файл на запись "w". utf-8 распознает русские буквы
    with open(filename, "w", encoding="utf-8") as f:
        #записываем словарь в файл (ensure_ascii=False-кириллица, indent=2-отступы
        json.dump(data, f, ensure_ascii=False, indent=2)

def load_game(filename):
    #Открываем файл на чтение "r" и превращаем текст обратно в словарь Python
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data
