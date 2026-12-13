class Hero:
    """Базовий герой."""

    def __init__(self, name, hp, attack):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.attack = attack

    def special(self, target):
        """Звичайний удар."""
        self.hit(target, self.attack)

    def hit(self, target, damage):
        target.hp = max(0, target.hp - damage)
        print(f"{self.name} завдає {damage} шкоди по {target.name}. "
              f"HP цілі: {target.hp}")


class Warrior(Hero):
    def __init__(self, name):
        super().__init__(name, hp=150, attack=20)

    def special(self, target):
        """Потужний удар: подвійна шкода."""
        self.hit(target, self.attack * 2)


class Mage(Hero):
    def __init__(self, name):
        super().__init__(name, hp=90, attack=30)

    def special(self, target):
        """Вогняна куля: шкода атаки плюс 20."""
        self.hit(target, self.attack + 20)


class Archer(Hero):
    def __init__(self, name):
        super().__init__(name, hp=110, attack=22)

    def special(self, target):
        """Подвійний постріл: дві стріли поспіль."""
        self.hit(target, self.attack)
        self.hit(target, self.attack)


class Paladin(Hero):
    def __init__(self, name):
        super().__init__(name, hp=130, attack=18)

    def special(self, target):
        """Святий удар: 150% шкоди та лікування на половину цієї шкоди."""
        damage = int(self.attack * 1.5)
        self.hit(target, damage)
        self.hp = min(self.max_hp, self.hp + damage // 2)
        print(f"HP паладина {self.name}: {self.hp}")
