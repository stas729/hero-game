from heroes import Hero, Warrior, Mage, Archer

CLASSES = {"1": Warrior, "2": Mage, "3": Archer}


def main():
    print("1 - Воїн\n2 - Маг\n3 - Лучник")
    choice = input("Обери героя: ")
    while choice not in CLASSES:
        choice = input("Введи номер зі списку: ")

    name = input("Ім'я героя: ")
    hero = CLASSES[choice](name)
    enemy = Hero("Гоблін", hp=100, attack=10)
    hero.special(enemy)


if __name__ == "__main__":
    main()
