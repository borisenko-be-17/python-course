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

def count_visited (visited):  #w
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

#Берет пары из all_items. если предмета нет,кладет название зала в список
#внутри look
def get_halls_with_items(all_items, inventory):                
   return [room for item, room in all_items.items() if item not in inventory]

#Длина списка всегда равна числу всех залов.
#внутри look (alarm_status)
def get_high_alarm_halls(hall_levels, threshold=3):
   return [
      f"{hall} (высокая тревога)" if level >= threshold else f"{hall} (норма)"
      for hall, level in hall_levels.items()
    ]

#список доступных действий в зале
#moves-генератор, превращает соседние залы в команды "go <зал>"
#takes=генератор с условием, берет предметы из текущего зала которых еще нет в рюкзаке
#внутри look
def get_available_actions(hall, routes, all_items, inventory):      
   moves = [f"go {room}" for room in routes.get(hall, [])]
   takes = [
      f"take {item}"
      for item, room in all_items.items()
      if room == hall and item not in inventory
    ]
   return moves + takes

#генератор предупреждений через yield
#в самом конце цикла while в main.py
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