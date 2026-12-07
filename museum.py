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
   print("Доступные команды: look, go <зал>, take <предмет>, use <предмет>, exit")

def raise_alarm(alarm, amount=1):
   new_alarm = alarm + amount
   return new_alarm

def get_upper_halls (halls):
   return [h.upper() for h in halls]

def get_not_visited (halls, visited):
   return [h for h in halls if h not in visited]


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