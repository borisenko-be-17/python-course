import json
import random
import museum
import storage 

SAVE_FILE = "museum_save.json" #имя файла, в который записывается прогресс

if __name__ == "__main__":
    random.seed(7)
    museum.show_map()

    hall = "lobby"
    inventory = []       #список подобранных предметов
    found_items = []     #список всех найденных предметов, используем в take
    flash = False        
    alarm = 0
    visited = set()
    museum.visit(visited, hall)

    while True:
        command = input("\nВведите команду: ").strip().lower()
#help
        if command == "help":
            museum.show_help()
#exit
        elif command == "exit":
            print("Вы закончили игру.")
            break
#save
        elif command == "save":
            #вызываем функцию из storage.py и передаем ей все текущие переменные игры
            storage.save_game(SAVE_FILE, hall, alarm, inventory, found_items, visited)
            print(f"Игра сохранена в {SAVE_FILE}.")
#load
        elif command == "load":             #try-здесь лежит код, который может вызвать ошибку
                                            #except срабатывает только если в try случилось исключение
            try:
                
                #читаем словарь с сохраненными данными из museum_save.json
                data = storage.load_game(SAVE_FILE)

                #достаем значения из словаря и перезаписываем текущие переменные игры
                hall = data["hall"]
                alarm = data["alarm"]
                inventory = data["inventory"]
                found_items = data["found_items"]
                visited = set(data["visited"])          #превращаем список обратно во множество set
                if "flashlight" not in inventory:
                    flash = False
                print(f"Игра загружена! Вы в зале {hall}, уровень тревоги: {alarm}.")
            except FileNotFoundError:
                #сработает, если игрок нажал load, а файл сохранения еще ни разу не создавался
                print("Файл сохранения не найден.")
            except (json.JSONDecodeError, KeyError):
                #сработает, если файл museum_save.json сломан вручную или в нем не хватает полей
                print("Ошибка: файл сохранения поврежден.")

#look
        elif command == "look":
            print(museum.describe(hall))
            if hall == "lobby" and "flashlight" not in inventory:
                print("На столе лежит фонарик (flashlight).")
            elif hall == "storage" and "artifact" not in inventory:
                print("На столе лежит артефакт (artifact).")

            not_see = museum.get_not_visited(museum.HALLS, visited)
            if not_see:
                print(f"Осмотрено {museum.count_visited(visited)} из {len(museum.HALLS)}")
                print("Еще не осмотрены:", ", ".join(not_see))
            else:
                print("Вы осмотрели все залы.")

            #вывод результатов генераторов списков
            item_halls = museum.get_halls_with_items(museum.ALL_ITEMS, inventory)
            print("Залы с неподобранными предметами:", ", ".join(item_halls) if item_halls else "нет")

            #вызываем генератор доступных команд (go ... и take ...) для текущего зала
            actions = museum.get_available_actions(hall, museum.ROUTES, museum.ALL_ITEMS, inventory)
            print("Доступные действия здесь:", ", ".join(actions))

            #вызываем генератор с полным условием (показывает, в каких залах высокая охрана)
            alarm_status = museum.get_high_alarm_halls(museum.HALL_ALARM_LEVELS)
            print("Охрана по залам:", ", ".join(alarm_status))

#go
        elif command.startswith("go "):
            direction = command[3:].strip()
            if direction != "lobby" and direction != "paintings" and not flash:
                if "flashlight" not in inventory:
                    print("Впереди темно. Возьмите фонарик.")
                else:
                    print("Фонарик выключен, ничего не видно. Включите фонарик.")
            else:
                new_hall = museum.move(hall, direction)
                if new_hall == hall:
                    print(f"Из {hall} нельзя пройти в {direction}.", end=" ")
                    alarm = museum.raise_alarm(alarm)
                    print(f"Уровень тревоги: {alarm}")
                else:
                    hall = new_hall
                    museum.visit(visited, hall)
                    print(f"Вы перешли в {hall}")
                    if hall == "backdoor":
                        if "artifact" in inventory:
                            print("Вы вынесли артефакт через служебный выход! Победа!")
                            break
                        else:
                            print("Артефакта нет, сначала заберите его из хранилища.")

#случайные события
                    if hall != "lobby":
                        event = random.randint(1, 10)
                        if event <= 3:
                            print("В соседнем зале послышался странный звук")
                        if event == 4 or event == 5:
                            print("Сработал скрытый датчик движения!", end=" ")
                            alarm = museum.raise_alarm(alarm, 2)
                            print(f"Уровень тревоги: {alarm}")
                        if event == 6 and "flashlight" not in inventory:
                            inventory.append("flashlight")
                            if "flashlight" not in found_items:
                                found_items.append("flashlight")
                            print("Вы нашли запасной фонарик")

# take
        elif command.startswith("take "):
            if command == "take artifact":
                if hall == "storage":
                    if "artifact" not in inventory:
                        inventory.append("artifact")
                        if "artifact" not in found_items:
                            found_items.append("artifact")
                        print("Вы подобрали артефакт, идите к служебному выходу")
                    else:
                        print("Артефакт уже у вас, идите к служебному выходу")
                else:
                    print("Тут нет артефакта.", end=" ")
                    alarm = museum.raise_alarm(alarm)
                    print(f"Уровень тревоги: {alarm}")

            elif command == "take flashlight":
                if hall == "lobby":
                    if "flashlight" not in inventory:
                        inventory.append("flashlight")
                        if "flashlight" not in found_items:
                            found_items.append("flashlight")
                        print("Вы подобрали фонарик")
                    else:
                        print("Фонарик уже у вас")
                else:
                    print("Тут нет фонарика.", end=" ")
                    alarm = museum.raise_alarm(alarm)
                    print(f"Уровень тревоги: {alarm}")
            else:
                print("Нет такого предмета.", end=" ")
                alarm = museum.raise_alarm(alarm)
                print(f"Уровень тревоги: {alarm}")

# use
        elif command.startswith("use "):
            if command == "use flashlight":
                if "flashlight" in inventory:
                    flash = not flash
                    print("Фонарик включен" if flash else "Фонарик выключен")
                else:
                    print("У вас нет фонарика.", end=" ")
                    alarm = museum.raise_alarm(alarm)
                    print(f"Уровень тревоги: {alarm}")
            else:
                print("Нет такого предмета.", end=" ")
                alarm = museum.raise_alarm(alarm)
                print(f"Уровень тревоги: {alarm}")

        else:
            print("Такой команды не существует.", end=" ")
            alarm = museum.raise_alarm(alarm)
            print(f"Уровень тревоги: {alarm}")

        #прогоняем alarm_warnings из museum.py
        #если тревога<3, цикл ничего не выведет
        #если тревога 3 или 4, то напечатает предупреждение
        for warning in museum.alarm_warnings(alarm):
            print(warning)

        if alarm >= 5:
            print("Сработала сигнализация! Уровень тревоги достиг 5. Поражение!")
            break
