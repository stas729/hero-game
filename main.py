from heroes import Hero, Warrior, Mage, Archer, Paladin

CLASSES = {"1": Warrior, "2": Mage, "3": Archer, "4": Paladin}


def main():
    print("1 - Воїн\n2 - Маг\n3 - Лучник\n4 - Паладин")
    choice = input("Обери героя: ")
    while choice not in CLASSES:
        choice = input("Введи номер зі списку: ")

    name = input("Ім'я героя: ")
    hero = CLASSES[choice](name)
    enemy = Hero("Гоблін", hp=100, attack=10)
    hero.special(enemy)


if __name__ == "__main__":
    main()
