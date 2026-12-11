HALLS = ["lobby", "backdoor", "paintings", "sculptures", "archeo", "storage"]

DESCRIPTIONS = {
    "lobby": "Вы в лобби (lobby). Свет горит только тут. Пути: paintings (зал живописи), sculptures (зал скульптур), backdoor (служебный выход)",
    "backdoor": "Вы у служебного выхода (backdoor). Пути: lobby.",
    "paintings": "Вы в зале живописи (paintings). Пути: lobby (лобби), archeo (зал археологии).",
    "sculptures": "Вы в зале скульптур (sculptures). Пути: lobby (лобби).",
    "archeo": "Вы в зале археологии (archeo). Пути: paintings (зал живописи), storage (хранилище).",
    "storage": "Вы в хранилище (storage). Пути: archeo."
}

ROUTES =  {
    "lobby": ["backdoor", "paintings", "sculptures"],
    "backdoor": ["lobby"],
    "paintings": ["lobby", "archeo"],
    "sculptures": ["lobby"],
    "archeo": ["paintings", "storage"],
    "storage": ["archeo"]
}

ALL_ITEMS = {
    "flashlight": "lobby",
    "artifact": "storage"
}

HALL_ALARM_LEVELS = {
    "lobby": 1,
    "backdoor": 2,
    "paintings": 2,
    "sculptures": 3,
    "archeo": 4,
    "storage": 5
}

def describe (hall):
   return DESCRIPTIONS.get (hall, "Такого зала не существует")

def move (hall,direction):
   available = ROUTES.get(hall, [])
   if direction in available:
      return direction
   return hall

def visit (visited, hall):
   if hall in HALLS:
      visited.add (hall)
   return visited

def count_visited (visited):
   return len (visited)

def show_help ():
   print("Доступные команды: look, go <зал>, take <предмет>, use <предмет>, save, load, exit")

def raise_alarm(alarm, amount=1):
   new_alarm = alarm + amount
   return new_alarm

def get_upper_halls (halls):
   return [h.upper() for h in halls]

def get_not_visited (halls, visited):
   return [h for h in halls if h not in visited]

def get_halls_with_items(all_items, inventory):                #список залов с неподобранными предметами
   return [room for item, room in all_items.items() if item not in inventory]

def get_high_alarm_halls(hall_levels, threshold=3):
   return [
      f"{hall} (высокая тревога)" if level >= threshold else f"{hall} (норма)"
      for hall, level in hall_levels.items()
    ]

def get_available_actions(hall, routes, all_items, inventory):       #список доступных действий в зале
   moves = [f"go {room}" for room in routes.get(hall, [])]
   takes = [
      f"take {item}"
      for item, room in all_items.items()
      if room == hall and item not in inventory
    ]
   return moves + takes

def alarm_warnings(alarm):
   if alarm >= 3:
      yield "Внимание! Уровень тревоги повышен, датчики на взводе!"
   elif alarm >= 4:
      yield "Критическая тревога! Еще одна ошибка — сработает сигнализация!"

def show_map ():
   print("Добро пожаловать на ночную смену в музее!")
   print("Цель: найдите пропажу и выйдите через служебный выход.")
   print("Введите help, чтобы узнать список команд.")
   print("Все залы музея: ", ", ".join (get_upper_halls(HALLS)))
   print("""
Схема залов музея:
[backdoor] --- [lobby] --- [sculptures]
                  |
             [paintings]
                  |
               [archeo]
                  |
               [storage]
   """)