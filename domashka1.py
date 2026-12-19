print("Задача 1: Книга")


class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages
        self.read_pages = 0
        self.days = 0

    def read(self):
        self.days += 1
        self.read_pages += 20
        if self.read_pages >= self.pages:
            self.read_pages = self.pages
            print(f"День {self.days}: прочитано {self.read_pages}/{self.pages} стр. Книга дочитана!")
        else:
            print(f"День {self.days}: прочитано {self.read_pages}/{self.pages} стр.")


my_book = Book("Гарри Поттер", 100)
while my_book.read_pages < my_book.pages:
    my_book.read()

print("Итого дней:", my_book.days)


print("\nЗадача 2: Лампочка")


class Lamp:
    def __init__(self, place):
        self.place = place
        self.is_on = False

    def press_button(self):
        if self.is_on:
            self.is_on = False
            print(f"{self.place}: выключили")
        else:
            self.is_on = True
            print(f"{self.place}: включили")


lamp = Lamp("Комната")
lamp.press_button()
lamp.press_button()
lamp.press_button()
lamp.press_button()
lamp.press_button()

bedroom = Lamp("Спальня")
kitchen = Lamp("Кухня")
bedroom.press_button()
kitchen.press_button()
kitchen.press_button()


print("\nЗадача 3: Кошелёк Азамата")


class Wallet:
    def __init__(self, balance):
        self.balance = balance

    def spend(self, money, thing):
        if self.balance >= money:
            self.balance -= money
            print(f"Купил {thing} за {money} сом, осталось {self.balance} сом")
        else:
            print(f"Не хватает денег! На {thing} нужно {money} сом, а есть только {self.balance} сом")


wallet = Wallet(500)
wallet.spend(70, "мороженое")
wallet.spend(250, "кино")
wallet.spend(300, "игрушку")
print("Остаток в кошельке:", wallet.balance)


print("\nЗадача X: Игровой герой")


class Hero:
    def __init__(self, name):
        self.name = name
        self.hp = 100

    def take_hit(self):
        if self.hp <= 0:
            print(f"{self.name} уже проиграл")
            return
        self.hp -= 30
        if self.hp <= 0:
            self.hp = 0
            print(f"{self.name} получил удар, hp: {self.hp}. Герой проиграл!")
        else:
            print(f"{self.name} получил удар, hp: {self.hp}")

    def drink_potion(self):
        if self.hp <= 0:
            print(f"{self.name} уже проиграл, зелье не поможет")
            return
        self.hp += 20
        if self.hp > 100:
            self.hp = 100
        print(f"{self.name} выпил зелье, hp: {self.hp}")


hero = Hero("Макс")
hero.take_hit()
hero.take_hit()
hero.drink_potion()
hero.take_hit()
hero.take_hit()
hero.drink_potion()
hero.drink_potion()
hero.take_hit()
hero.take_hit()
print("Итоговое hp:", hero.hp)