from abc import ABC, abstractmethod


class Spell(ABC):
    """базовый абстрактный класс заклинания."""

    def __init__(self, name, damage, mana_cost):
        # сохраняем название, урон и стоимость заклинания
        self.name = name
        self.damage = damage
        self.mana_cost = mana_cost

    @abstractmethod
    def cast(self):
        # метод должен быть реализован в наследнике
        pass


class Fireball(Spell):
    """заклинание огненный шар."""

    def __init__(self):
        # создаем заклинание с готовыми значениями
        super().__init__("Fireball", 35, 15)

    def cast(self):
        # возвращаем урон заклинания
        return self.damage


class IceLance(Spell):
    """заклинание ледяное копье."""

    def __init__(self):
        # создаем заклинание с готовыми значениями
        super().__init__("IceLance", 25, 10)

    def cast(self):
        # возвращаем урон заклинания
        return self.damage


class LightningBolt(Spell):
    """заклинание удар молнии."""

    def __init__(self):
        # создаем заклинание с готовыми значениями
        super().__init__("LightningBolt", 40, 20)

    def cast(self):
        # возвращаем урон заклинания
        return self.damage
