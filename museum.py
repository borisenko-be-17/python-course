def show_help ():
   print("Доступные команды: look, go <зал>, take <предмет>, use <предмет>, exit")

def describe (hall):
   if hall == "lobby":
      print ("Вы в лобби (lobby). Свет горит только тут. Пути: paintings (зал живописи),"
        "sculptures (зал скульптур), backdoor (служебный выход)")
   elif hall == "backdoor":
      print("Вы у служебного выхода (backdoor). Пути: lobby.")
   elif hall == "paintings":
      print ("Вы в зале живописи (paintings). Пути: lobby (лобби), archeo (зал археологии).")
   elif hall == "sculptures":
      print ("Вы в зале скульптур (sculptures). Пути: lobby (лобби).")
   elif hall == "archeo":
      print ("Вы в зале археологии (archeo). Пути: paintings (зал живописи), storage (хранилище).")
   elif hall == "storage":
      print ("Вы в хранилище (storage). Пути: archeo.")

def move(hall, direction):
   if hall == "lobby":
      if direction == "backdoor":
         print("Вы подошли к служебному выходу (backdoor).")
         return direction
      elif direction == "paintings":
         print("Вы перешли в зал живописи (paintings).")
         return direction
      elif direction == "sculptures":
         print("Вы перешли в зал скульптур (sculptures).")
         return direction
   
   elif hall == "backdoor":
      if direction == "lobby":
         print ("Вы вернулись в лобби (lobby).")
         return direction
      
   elif hall == "paintings":
      if direction == "lobby":
         print ("Вы вернулись в лобби (lobby).")
         return direction
      elif direction == "archeo":
         print ("Вы перешли в зал археологии (archeo).")
         return direction
      
   elif hall == "sculptures":
      if direction == "lobby":
         print ("Вы вернулись в лобби (lobby).")
         return direction

   elif hall == "archeo":
      if direction == "paintings":
         print("Вы перешли в зал живописи (paintings).")
         return direction
      elif direction == "storage":
         print("Вы вошли в хранилище (storage).")
         return direction

   elif hall == "storage":
      if direction == "archeo":
         print ("Вы перешли в зал археологии (archeo).")
         return direction
   return hall

def raise_alarm(alarm, amount=1):
   new_alarm = alarm + amount
   print (f"Уровень тревоги: {new_alarm}")
   return new_alarm

def show_map ():
   print("Добро пожаловать на ночную смену в музее!")
   print("Цель: найдите пропажу и выйдите через служебный выход.")
   print("Введите help, чтобы узнать список команд.")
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