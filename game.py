import json
import random
from models import Item, Hall, AlarmHall, Player
from storage import SaveManager


class MuseumGame:
    #константа класса
    MAX_ALARM = 5

    #инициализирует игру, игрока и залы
    def __init__(self, save_manager=None):
        #запускается само в момент вызова game=MuseumGame() в main.py
        self.save_manager = save_manager or SaveManager()
        self.player = Player("lobby")
        self._alarm = 0
        self.halls = self._create_halls()

    #возвращает текущий уровень тревоги
    #запрещает изменять его напрямую
    @property
    def alarm(self):
        return self._alarm

    #повышает тревогу с проверкой ошибок
    def raise_alarm(self, amount=1):
        if amount <= 0:
            raise ValueError("увеличение тревоги должно быть положительным")
        self._alarm = min(self.MAX_ALARM, self._alarm + amount)
        return self._alarm

    #создает залы и раскладывает предметы
    def _create_halls(self):        #нижние подчеркивание значит, что метод вызывался только при старте в init
        halls = {
            "lobby": Hall(
                "lobby",
                "Вы в лобби (lobby). Свет горит только тут. Пути: paintings (зал живописи), sculptures (зал скульптур), backdoor (служебный выход)",
                ["backdoor", "paintings", "sculptures"],
                alarm_level=1,
            ),
            "backdoor": Hall(
                "backdoor",
                "Вы у служебного выхода (backdoor). Пути: lobby.",
                ["lobby"],
                alarm_level=2,
            ),
            "paintings": Hall(
                "paintings",
                "Вы в зале живописи (paintings). Пути: lobby (лобби), archeo (зал археологии).",
                ["lobby", "archeo"],
                alarm_level=2,
            ),
            "sculptures": Hall(
                "sculptures",
                "Вы в зале скульптур (sculptures). Пути: lobby (лобби).",
                ["lobby"],
                alarm_level=3,
            ),
            "archeo": AlarmHall(
                "archeo",
                "Вы в зале археологии (archeo). Пути: paintings (зал живописи), storage (хранилище).",
                ["paintings", "storage"],
                alarm_level=4,
                alarm_increase=1,       #на сколько поднимается тревога при входе
            ),
            "storage": AlarmHall(
                "storage",
                "Вы в хранилище (storage). Пути: archeo.",
                ["archeo"],
                alarm_level=5,
                alarm_increase=1,
            ),
        }
        halls["lobby"].add_item(Item("flashlight", "фонарик (flashlight)"))
        halls["storage"].add_item(Item("artifact", "артефакт (artifact)"))
        return halls

    #возвращает список неосмотренных залов
    def get_not_visited(self):
        return [name for name in self.halls if name not in self.player.visited]

    #возвращает залы с неподобранными предметами
    def get_halls_with_items(self):
        return [name for name, hall in self.halls.items() if hall.items]

    #возвращает статус охраны по залам
    def get_high_alarm_halls(self, threshold=3):
        return [
            f"{name} (высокая тревога)" if hall.alarm_level >= threshold else f"{name} (норма)"
            for name, hall in self.halls.items()
        ]

    #возвращает список доступных команд в зале
    def get_available_actions(self):
        current = self.halls[self.player.hall]
        moves = [f"go {room}" for room in current.routes]
        takes = [f"take {item.name}" for item in current.items]
        return moves + takes

    #генератор предупреждений при высокой тревоге
    def alarm_warnings(self):
        if self._alarm >= 4:
            yield "Критическая тревога! Еще одна ошибка — сработает сигнализация!"
        elif self._alarm >= 3:
            yield "Внимание! Уровень тревоги повышен, датчики на взводе!"

    #выводит схему залов и цель игры
    def show_map(self):
        upper_halls = [h.upper() for h in self.halls]
        print("Добро пожаловать на ночную смену в музее!")
        print("Цель: найдите пропажу и выйдите через служебный выход.")
        print("Введите help, чтобы узнать список команд.")
        print("Все залы музея:", ", ".join(upper_halls))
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

    #выводит список доступных команд
    def show_help(self):
        print("Доступные команды: look, go <зал>, take <предмет>, use <предмет>, save, load, exit")

    #обрабатывает команду осмотра зала. для look
    def handle_look(self):
        current = self.halls[self.player.hall]
        print(current.description)
        for item in current.items:
            print(f"На столе лежит {item}.")

        not_see = self.get_not_visited()
        if not_see:
            print(f"Осмотрено {len(self.player.visited)} из {len(self.halls)}")
            print("Еще не осмотрены:", ", ".join(not_see))
        else:
            print("Вы осмотрели все залы.")

        item_halls = self.get_halls_with_items()
        print("Залы с неподобранными предметами:", ", ".join(item_halls) if item_halls else "нет")

        actions = self.get_available_actions()
        print("Доступные действия здесь:", ", ".join(actions))

        alarm_status = self.get_high_alarm_halls()
        print("Охрана по залам:", ", ".join(alarm_status))

    #обрабатывает переход в другой зал. для go
    def handle_go(self, direction):
        current = self.halls[self.player.hall]
        if direction not in ("lobby", "paintings") and not self.player.flashlight_on:
            if not self.player.has_item("flashlight"):
                print("Впереди темно. Возьмите фонарик.")
            else:
                print("Фонарик выключен, ничего не видно. Включите фонарик.")
            return False

        if direction not in current.routes:
            print(f"Из {current.name} нельзя пройти в {direction}.", end=" ")
            self.raise_alarm(1)
            print(f"Уровень тревоги: {self.alarm}")
            return False

        next_hall = self.halls[direction]
        #полиморфизм: hall сам решает, повышать тревогу или нет
        print(next_hall.enter(self.player, self))

        if self.player.hall == "backdoor":
            if self.player.has_item("artifact"):
                print("Вы вынесли артефакт через служебный выход! Победа!")
                return True
            else:
                print("Артефакта нет, сначала заберите его из хранилища.")

        if self.player.hall != "lobby":
            self._trigger_random_event()
        return False

    #обрабатывает случайные события при переходе
    def _trigger_random_event(self):
        event = random.randint(1, 10)
        if event <= 3:
            print("В соседнем зале послышался странный звук")
        elif event in (4, 5):
            print("Сработал скрытый датчик движения!", end=" ")
            self.raise_alarm(2)
            print(f"Уровень тревоги: {self.alarm}")
        elif event == 6 and not self.player.has_item("flashlight"):
            self.player.add_item("flashlight")
            print("Вы нашли запасной фонарик")

    #подбор предмета в зале. для take
    def handle_take(self, item_name):
        current = self.halls[self.player.hall]
        if self.player.has_item(item_name):
            print(f"Предмет {item_name} уже у вас.")
            return

        item = current.remove_item(item_name)
        if item:
            self.player.add_item(item.name)
            if item.name == "artifact":
                print("Вы подобрали артефакт, идите к служебному выходу")
            elif item.name == "flashlight":
                print("Вы подобрали фонарик")
            else:
                print(f"Вы подобрали {item.name}")
        else:
            print("Тут нет такого предмета.", end=" ")
            self.raise_alarm(1)
            print(f"Уровень тревоги: {self.alarm}")

    #использование предмета. для use

    def handle_use(self, item_name):
        if item_name == "flashlight":
            try:        #поднимает тревогу, если я пытаюсь использовать фонарик, а у меня его нет
                is_on = self.player.toggle_flashlight()
                print("Фонарик включен" if is_on else "Фонарик выключен")
            except ValueError as e:
                print(e, end=" ")
                self.raise_alarm(1)
                print(f"Уровень тревоги: {self.alarm}")
        else:
            print("Нет такого предмета.", end=" ")
            self.raise_alarm(1)
            print(f"Уровень тревоги: {self.alarm}")

    #загружает сохранение и синхронизирует предметы
    def load_progress(self):
        data = self.save_manager.load()     #читает словарь из json файла и передает данные ниже
        self.player.load_state(
            hall=data["hall"],
            inventory=data["inventory"],
            found_items=data["found_items"],
            visited=set(data["visited"]),
        )
        self._alarm = data["alarm"]
        #убираем из залов предметы, которые уже у игрока
        for hall in self.halls.values():
            for item_name in self.player.inventory:
                hall.remove_item(item_name)

    #запускает главный игровой цикл
    def run(self):
        random.seed(7)
        self.show_map()

        while True:
            command = input("\nВведите команду: ").strip().lower()

            if command == "help":
                self.show_help()
            elif command == "exit":
                print("Вы закончили игру.")
                break
            elif command == "save":
                self.save_manager.save(self)
                print(f"Игра сохранена в {self.save_manager.filename}.")
            elif command == "load":
                try:
                    self.load_progress()
                    print(f"Игра загружена! Вы в зале {self.player.hall}, уровень тревоги: {self.alarm}.")
                except FileNotFoundError:
                    print("Файл сохранения не найден.")
                except (json.JSONDecodeError, KeyError):
                    print("Ошибка: файл сохранения поврежден.")
            elif command == "look":
                self.handle_look()
            elif command.startswith("go "):
                direction = command[3:].strip()
                if self.handle_go(direction):       #если игрок дошел с артифактом до выхода
                    break
            elif command.startswith("take "):
                item_name = command[5:].strip()
                self.handle_take(item_name)
            elif command.startswith("use "):
                item_name = command[4:].strip()
                self.handle_use(item_name)
            else:
                print("Такой команды не существует.", end=" ")
                self.raise_alarm(1)
                print(f"Уровень тревоги: {self.alarm}")

            for warning in self.alarm_warnings():
                print(warning)

            if self.alarm >= self.MAX_ALARM:
                print("Сработала сигнализация! Уровень тревоги достиг 5. Поражение!")
                break
