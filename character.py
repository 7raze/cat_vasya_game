from unit import Unit


class Character(Unit):
    """класс персонажа: воин, маг или охотник."""

    VALID_CLASSES = ("warrior", "mage", "hunter")

    def __init__(
        self,
        strength,
        dexterity,
        constitution,
        wisdom,
        intelligence,
        charisma,
        character_class,
    ):
        # проверяем правильность выбранного класса
        if character_class not in self.VALID_CLASSES:
            raise ValueError("неверный класс персонажа")

        # вызываем конструктор родительского класса
        super().__init__(
            strength,
            dexterity,
            constitution,
            wisdom,
            intelligence,
            charisma,
        )

        # сохраняем класс персонажа
        self.character_class = character_class

        # сразу считаем основные показатели
        self.max_health = self.calculate_max_health()
        self.health = self.max_health
        self.damage = self.calculate_damage()
        self.defense = self.calculate_defense()
        self.max_mana = self.calculate_max_mana()
        self.mana = self.max_mana

    def calculate_max_health(self):
        # считаем максимальное здоровье
        return int(self.constitution * 10 + self.strength / 2)

    def calculate_damage(self):
        # считаем урон для каждого класса
        if self.character_class == "warrior":
            return int(self.strength * 2.2 + self.constitution / 3)

        if self.character_class == "mage":
            return int(self.intelligence * 2.5 + self.wisdom / 2)

        return int(self.dexterity * 1.9 + self.strength / 3)

    def calculate_defense(self):
        # считаем защиту для каждого класса
        if self.character_class == "warrior":
            return int(self.constitution * 1.8 + self.strength / 4)

        if self.character_class == "mage":
            return int(self.wisdom * 1.3 + self.intelligence / 6)

        return int(self.dexterity * 1.6 + self.constitution / 5)

    def calculate_max_mana(self):
        # считаем максимальную ману для каждого класса
        if self.character_class == "warrior":
            return int(self.intelligence + self.strength / 2)

        if self.character_class == "mage":
            return int(self.intelligence * 3 + self.wisdom)

        return int(self.dexterity * 1.5 + self.wisdom / 2)
