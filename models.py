# models.py

class Item:
    """Класс предмета (фонарик, артефакт)."""

    def __init__(self, name: str, label: str = ""):
        self.name = name      # системное имя: "flashlight", "artifact"
        self.label = label    # русское название для вывода: "фонарик (flashlight)"

    def __str__(self) -> str:
        # Срабатывает при print(item) или f"{item}"
        return self.label if self.label else self.name

    def __eq__(self, other) -> bool:
        #позволяет сравнивать предметы через == в тестах
        if isinstance(other, Item):
            return self.name == other.name
        return False


class Hall:
    """Базовый класс обычного зала музея."""

    def __init__(self, name: str, description: str, routes: list[str], alarm_level: int = 1):
        self.name = name
        self.description = description
        self.routes = routes              #список соседних залов, куда можно пройти
        self.alarm_level = alarm_level    #уровень охраны зала (для генератора)
        self.items: list[Item] = []       #предметы, лежащие в этом зале

    def add_item(self, item: Item):
        """Положить предмет в зал."""
        if item not in self.items:
            self.items.append(item)

    def remove_item(self, item_name: str) -> Item | None:
        """Забрать предмет из зала по имени и вернуть его."""
        for item in self.items:
            if item.name == item_name:
                self.items.remove(item)
                return item
        return None

    def has_item(self, item_name: str) -> bool:
        """Проверить, есть ли предмет в зале."""
        return any(item.name == item_name for item in self.items)

    def enter(self, player, game) -> str:
        """Вход в обычный зал. Уровень тревоги НЕ меняется."""
        player.move_to(self.name)
        return f"Вы перешли в {self.name}"

    def __str__(self) -> str:
        return f"Зал [{self.name}]: {self.description}"


class AlarmHall(Hall):
    """Зал с усиленной охраной (наследник Hall)."""

    def __init__(
        self,
        name: str,
        description: str,
        routes: list[str],
        alarm_level: int = 4,
        alarm_increase: int = 1,
    ):
        # Вызываем конструктор родителя (Hall), чтобы не дублировать код
        super().__init__(name, description, routes, alarm_level)
        self.alarm_increase = alarm_increase

    def enter(self, player, game) -> str:
        """Полиморфизм: переопределяем вход — здесь он повышает тревогу!"""
        player.move_to(self.name)
        game.raise_alarm(self.alarm_increase)
        return (
            f"Вы перешли в {self.name}. "
            f"Сработала охрана зала! Уровень тревоги: {game.alarm}"
        )


class Player:
    """Класс игрока. Хранит текущий зал, инвентарь и посещённые залы."""

    def __init__(self, start_hall: str = "lobby"):
        self._hall = start_hall
        self._inventory: list[str] = []     # защищённый список подобранных предметов
        self._found_items: list[str] = []   # защищённый список всех найденных предметов
        self._visited: set[str] = {start_hall}
        self._flashlight_on: bool = False

    #cвойства (@property) для безопасного чтения данных снаружи
    @property
    def hall(self) -> str:
        return self._hall

    @property
    def inventory(self) -> list[str]:
        # Возвращаем копию, чтобы нельзя было изменить список снаружи через append()
        return list(self._inventory)

    @property
    def found_items(self) -> list[str]:
        return list(self._found_items)

    @property
    def visited(self) -> set[str]:
        return set(self._visited)

    @property
    def flashlight_on(self) -> bool:
        return self._flashlight_on

    # --- Методы изменения состояния игрока ---
    def move_to(self, new_hall: str):
        self._hall = new_hall
        self._visited.add(new_hall)

    def add_item(self, item_name: str):
        if item_name not in self._inventory:
            self._inventory.append(item_name)
        if item_name not in self._found_items:
            self._found_items.append(item_name)

    def has_item(self, item_name: str) -> bool:
        return item_name in self._inventory

    def toggle_flashlight(self) -> bool:
        """Включает или выключает фонарик, если он есть в инвентаре."""
        if not self.has_item("flashlight"):
            raise ValueError("У вас нет фонарика.")
        self._flashlight_on = not self._flashlight_on
        return self._flashlight_on

    def load_state(self, hall: str, inventory: list[str], found_items: list[str], visited: set[str]):
        """Восстановление состояния игрока при загрузке сохранения."""
        self._hall = hall
        self._inventory = list(inventory)
        self._found_items = list(found_items)
        self._visited = set(visited)
        if "flashlight" not in self._inventory:
            self._flashlight_on = False

    def __str__(self) -> str:
        items_str = ", ".join(self._inventory) if self._inventory else "пусто"
        return f"Игрок в зале '{self._hall}' | Инвентарь: [{items_str}]"
