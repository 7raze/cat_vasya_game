from abc import ABC, abstractmethod


class Unit(ABC):
    """базовый абстрактный класс игрового юнита."""

    def __init__(
        self,
        strength,
        dexterity,
        constitution,
        wisdom,
        intelligence,
        charisma,
    ):
        # сохраняем основные характеристики
        self.strength = strength
        self.dexterity = dexterity
        self.constitution = constitution
        self.wisdom = wisdom
        self.intelligence = intelligence
        self.charisma = charisma

        # создаем список заклинаний и запас маны
        self.spells = []
        self.mana = 0

    def add_spell(self, spell):
        # добавляем заклинание в список
        self.spells.append(spell)

    def cast_spell(self, index):
        # выбираем заклинание по номеру
        spell = self.spells[index]

        # проверяем, хватает ли маны
        if self.mana < spell.mana_cost:
            raise ValueError("недостаточно маны")

        # тратим ману и возвращаем урон
        self.mana -= spell.mana_cost
        return spell.cast()

    @abstractmethod
    def calculate_max_health(self):
        # метод должен быть реализован в наследнике
        pass

    @abstractmethod
    def calculate_damage(self):
        # метод должен быть реализован в наследнике
        pass

    @abstractmethod
    def calculate_defense(self):
        # метод должен быть реализован в наследнике
        pass
