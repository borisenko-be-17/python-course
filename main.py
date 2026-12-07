import random
import museum
if __name__ == "__main__":
    random.seed (7)
    museum.show_map ()

    hall = "lobby"
    has_artifact = False
    flashlight = False #Есть фонарик или нет
    flash = False #Есть свет или нет
    alarm = 0
    visited = set ()
    museum.visit(visited, hall)

    while True:
        command = input("\nВведите команду: ").strip().lower()
    #help
        if command == "help":
            museum.show_help()
        elif command == "exit":
            print ("Вы закончили игру.")
            break
    #look
        elif command == "look":
            print (museum.describe (hall))
            if hall == "lobby" and not flashlight:
                print("На столе лежит фонарик (flashlight).")
            elif hall == "storage" and not has_artifact:
                print("На столе лежит артефакт.")
            not_see= museum.get_not_visited (museum.HALLS, visited)
            if not_see:
                print (f"Осмотрено {museum.count_visited(visited)} из {len(museum.HALLS)}")
                print ("Еще не осмотрены: ", ", ".join(not_see))
            else:
                print ("Вы осотрели все залы")
    #go
        elif command.startswith ("go "):
            direction = command[3:].strip()
            if direction != "lobby" and direction != "paintings" and flash == False:
                if flashlight == False:
                    print ("Впереди темно. Возьмите фонарик.")
                else:
                    print ("Фонарик выключен, ничего не видно. Включите фонарик")
            else:
                new_hall=museum.move (hall, direction)
                if new_hall == hall:
                    print (f"Из {hall} нельзя пройти в {direction}.", end = " ")
                    alarm = museum.raise_alarm (alarm)
                    print(f"Уровень тревоги: {alarm}")
                else:
                    hall = new_hall
                    museum.visit (visited, hall)
                    print (f"Вы перешли в {hall}")
                    if hall == "backdoor":
                        if has_artifact == True:
                            print("Вы вынесли артефакт через служебный выход! Победа!")
                            break
                        else:
                            print("Артефакта нет, сначала заберите его из хранилища.")
    #Случайные события
                    if hall != "lobby":
                        event = random.randint (1, 10)
                        if event <= 3:
                            print ("В соседнем зале послышался странный звук")
                        if event == 4 or event == 5:
                            print ("Сработал скрытый датчик движения!", end = " ")
                            alarm = museum.raise_alarm (alarm, 2)
                            print(f"Уровень тревоги: {alarm}")
                        if event == 6 and flashlight == False:
                            flashlight = True
                            print ("Вы нашли запасной фонарик")
    #take
        elif command.startswith ("take "):
            if command == "take artifact":
                if hall == "storage":
                    if has_artifact == False:
                        has_artifact = True
                        print ("Вы подобрали артефакт, идите к служебному выходу")
                    else:
                        print ("Артефакт уже у вас, идите к служебному выходу")
                else:
                    print ("Тут нет артефакта.", end = " ")
                    alarm = museum.raise_alarm(alarm)
                    print(f"Уровень тревоги: {alarm}")

            elif command == "take flashlight":
                if hall == "lobby":
                    if flashlight == False:
                        flashlight = True
                        print ("Вы подобрали фонарик")
                    else:
                        print ("Фонарик уже у вас")
                else:
                    print ("Тут нет фонарика.", end =" ")
                    alarm = museum.raise_alarm (alarm)
                    print(f"Уровень тревоги: {alarm}")
            else:
                print ("Нет такого предмета.", end = " ")
                alarm = museum.raise_alarm (alarm)
                print(f"Уровень тревоги: {alarm}")
    #use
        elif command.startswith ("use "):
            if command == "use flashlight":
                if flashlight == True:
                    if flash == False:
                        flash = True
                        print ("Фонарик включен")
                    else:
                        flash = False
                        print ("Фонарик выключен")
                else:
                    print ("У вас нет фонарика.", end = " ")
                    alarm = museum.raise_alarm (alarm)
                    print(f"Уровень тревоги: {alarm}")
            else:
                print ("Нет такого предмета.", end= " ")
                alarm = museum.raise_alarm (alarm)
                print(f"Уровень тревоги: {alarm}")
        else:
            print ("Такой команды не существует.", end = " ")
            alarm = museum.raise_alarm(alarm)
            print(f"Уровень тревоги: {alarm}")


        if alarm >= 5:
            print("Сработала сигнализация! Уровень тревоги достиг 5. Поражение!")
            break