from character import Character
from spells import Fireball, IceLance, LightningBolt


# создаем персонажа мага
hero = Character(
    strength=10,
    dexterity=12,
    constitution=12,
    wisdom=14,
    intelligence=16,
    charisma=8,
    character_class="mage",
)

# добавляем персонажу заклинания
hero.add_spell(Fireball())
hero.add_spell(IceLance())
hero.add_spell(LightningBolt())

# выводим характеристики персонажа
print("класс персонажа:", hero.character_class)
print("здоровье:", hero.health)
print("урон:", hero.damage)
print("защита:", hero.defense)
print("мана:", hero.mana)

# применяем первое заклинание
spell_damage = hero.cast_spell(0)

# выводим результат применения заклинания
print("урон от заклинания:", spell_damage)
print("мана после заклинания:", hero.mana)
