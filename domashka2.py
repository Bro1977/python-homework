print("Задание 1")
class Product:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def get_description(self) -> str:
        return f"Товар: {self.name}, цена: {self.price} сом"


class Food(Product):
    def __init__(self, name: str, price: float, shelf_life_days: int):
        super().__init__(name, price)
        self.shelf_life_days = shelf_life_days

    def get_description(self) -> str:
        return (
            f"Еда: {self.name}, цена: {self.price} сом, "
            f"срок годности: {self.shelf_life_days} дн."
        )


class Clothing(Product):
    def __init__(self, name: str, price: float, size: int | str):
        super().__init__(name, price)
        self.size = size

    def get_description(self) -> str:
        return (
            f"Одежда: {self.name}, цена: {self.price} сом, "
            f"размер: {self.size}"
        )


class Electronics(Product):
    def __init__(self, name: str, price: float, warranty_months: int):
        super().__init__(name, price)
        self.warranty_months = warranty_months

    def get_description(self) -> str:
        return (
            f"Техника: {self.name}, цена: {self.price} сом, "
            f"гарантия: {self.warranty_months} мес."
        )


products: list[Product] = [
    Food("Молоко", 95.0, 5),
    Food("Хлеб", 45.0, 2),
    Clothing("Футболка", 1200.0, 46),
    Clothing("Куртка", 5500.0, 52),
    Electronics("Наушники", 3200.0, 12),
    Electronics("Ноутбук", 68000.0, 24),
]

print("--- Описание всех товаров ---")
for item in products:
    print(item.get_description())

total_price = sum(item.price for item in products)
most_expensive = max(products, key=lambda item: item.price)
cheapest = min(products, key=lambda item: item.price)

print(f"\nОбщая стоимость всех товаров: {total_price} сом")
print(f"Самый дорогой товар: {most_expensive.name} ({most_expensive.price} сом)")
print(f"Самый дешёвый товар: {cheapest.name} ({cheapest.price} сом)")

print("Задание 2")
class Product:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def get_description(self) -> str:
        return f"Товар: {self.name}, цена: {self.price} сом"

    def final_price(self) -> float:
        return self.price


class Food(Product):
    def __init__(self, name: str, price: float, shelf_life_days: int):
        super().__init__(name, price)
        self.shelf_life_days = shelf_life_days

    def get_description(self) -> str:
        return (
            f"Еда: {self.name}, цена: {self.price} сом, "
            f"срок годности: {self.shelf_life_days} дн."
        )

    def final_price(self) -> float:
        if self.shelf_life_days < 3:
            return round(self.price * 0.7, 2)
        return self.price


class Clothing(Product):
    def __init__(self, name: str, price: float, size: int):
        super().__init__(name, price)
        self.size = size

    def get_description(self) -> str:
        return (
            f"Одежда: {self.name}, цена: {self.price} сом, "
            f"размер: {self.size}"
        )

    def final_price(self) -> float:
        if self.size > 48:
            return round(self.price * 0.8, 2)
        return self.price


class Electronics(Product):
    DELIVERY_FEE = 500.0

    def __init__(self, name: str, price: float, warranty_months: int):
        super().__init__(name, price)
        self.warranty_months = warranty_months

    def get_description(self) -> str:
        return (
            f"Техника: {self.name}, цена: {self.price} сом, "
            f"гарантия: {self.warranty_months} мес."
        )

    def final_price(self) -> float:
        return self.price + self.DELIVERY_FEE


cart: list[Product] = [
    Food("Йогурт", 100.0, 2),       # скидка 30% -> 70.0
    Food("Сыр", 400.0, 10),        # без скидки -> 400.0
    Clothing("Пальто", 5000.0, 50), # скидка 20% -> 4000.0
    Clothing("Рубашка", 2000.0, 44),# без скидки -> 2000.0
    Electronics("Мышь", 1500.0, 12),# +500 доставка -> 2000.0
]

for item in cart:
    print(f"{item.name}: базовая {item.price} сом -> итоговая {item.final_price()} сом")

cart_total = sum(item.final_price() for item in cart)
print(f"\nИтого к оплате за всю корзину: {cart_total} сом")


print("Задание 3")

class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age


class Student(Person):
    def __init__(self, name: str, age: int, grades: list[int] | None = None):
        super().__init__(name, age)
        self.grades: list[int] = list(grades) if grades else []

    def add_grade(self, grade: int) -> None:
        if 2 <= grade <= 5:
            self.grades.append(grade)
        else:
            print(f"Ошибка: оценка {grade} недопустима для {self.name}. Нужна оценка от 2 до 5.")

    def average_grade(self) -> float:
        if not self.grades:
            return 0.0
        return round(sum(self.grades) / len(self.grades), 2)


class Teacher(Person):
    def __init__(self, name: str, age: int, subject: str, students: list[Student] | None = None):
        super().__init__(name, age)
        self.subject = subject
        self.students: list[Student] = list(students) if students else []


class School:
    def __init__(self, name: str):
        self.name = name
        self.people: list[Person] = []

    def add_person(self, person: Person) -> None:
        self.people.append(person)

    def print_students_averages(self) -> None:
        print(f"--- Ученики школы «{self.name}» ---")
        for person in self.people:
            if isinstance(person, Student):
                print(
                    f"{person.name} ({person.age} лет): оценки {person.grades}, "
                    f"средний балл = {person.average_grade()}"
                )

    def find_top_student(self) -> Student | None:
        students = [person for person in self.people if isinstance(person, Student)]
        if not students:
            return None
        return max(students, key=lambda s: s.average_grade())


school = School("№12")

s1 = Student("Айбек", 15)
s2 = Student("Алина", 14)
s3 = Student("Тимур", 16)
s4 = Student("Мээрим", 15)

for g in [5, 4, 5, 5]:
    s1.add_grade(g)
for g in [5, 5, 5, 4]:
    s2.add_grade(g)
for g in [3, 4, 3]:
    s3.add_grade(g)
for g in [4, 4, 5]:
    s4.add_grade(g)

s1.add_grade(6)  # проверка сообщения об ошибке

teacher = Teacher("Елена Сергеевна", 38, "Математика", [s1, s2, s3, s4])

for p in [s1, s2, s3, s4, teacher]:
    school.add_person(p)

school.print_students_averages()

top_student = school.find_top_student()
if top_student:
    print(f"\nОтличник: {top_student.name} (средний балл: {top_student.average_grade()})")

print("Задание 4")

import random


class Hero:
    def __init__(self, name: str, hp: int = 100):
        self.name = name
        self.hp = hp

    @property
    def is_alive(self) -> bool:
        return self.hp > 0

    def attack(self, target: "Hero") -> int:
        return 0


class Warrior(Hero):
    def attack(self, target: Hero) -> int:
        damage = 20
        target.hp -= damage
        return damage


class Mage(Hero):
    def attack(self, target: Hero) -> int:
        damage = 30
        target.hp -= damage
        return damage


class Archer(Hero):
    def attack(self, target: Hero) -> int:
        damage = random.randint(15, 35)
        target.hp -= damage
        return damage


def get_first_alive(team: list[Hero]) -> Hero | None:
    for hero in team:
        if hero.is_alive:
            return hero
    return None


def has_alive_heroes(team: list[Hero]) -> bool:
    return any(hero.is_alive for hero in team)


team_a: list[Hero] = [
    Warrior("Артур"),
    Mage("Мерлин"),
    Archer("Леголас"),
]

team_b: list[Hero] = [
    Warrior("Рагнар"),
    Mage("Гэндальф"),
    Archer("Робин"),
]

rounds = 0

while has_alive_heroes(team_a) and has_alive_heroes(team_b):
    rounds += 1
    print(f"\n--- Раунд {rounds} ---")

    for attacker in team_a:
        if not attacker.is_alive:
            continue
        target = get_first_alive(team_b)
        if not target:
            break
        dmg = attacker.attack(target)
        print(f"[Команда А] {attacker.name} бьёт {target.name} на {dmg} урона (HP цели: {target.hp})")

    if not has_alive_heroes(team_b):
        break

    for attacker in team_b:
        if not attacker.is_alive:
            continue
        target = get_first_alive(team_a)
        if not target:
            break
        dmg = attacker.attack(target)
        print(f"[Команда Б] {attacker.name} бьёт {target.name} на {dmg} урона (HP цели: {target.hp})")

print("\n=== Итог битвы ===")
print(f"Битва длилась раундов: {rounds}")

if has_alive_heroes(team_a):
    survivors = [h for h in team_a if h.is_alive]
    winner_name = "Команда А"
else:
    survivors = [h for h in team_b if h.is_alive]
    winner_name = "Команда Б"

print(f"Победила: {winner_name}")
print("Выжившие герои:")
for hero in survivors:
    print(f"  - {hero.name} ({type(hero).__name__}, HP: {hero.hp})")


# 1. Что такое наследование? Приведи свой пример из жизни.
# Наследование — это механизм ООП, при котором новый класс (потомок/наследник) перенимает поля и методы другого класса (родителя/базового класса), чтобы не писать одинаковый код заново, и при необходимости добавляет свои свойства или меняет поведение.Пример из жизни: общий класс «Транспорт» (есть скорость, умеет ехать и тормозить), а от него наследуются «Велосипед» (добавляется тип тормозов) и «Электросамокат» (добавляется ёмкость батареи).

# 2. Что делает super() и когда он нужен?super() даёт доступ к методам родительского класса из класса-наследника. Он нужен, когда мы хотим вызвать логику родителя и дополнить её — например, в __init__, чтобы сначала инициализировать общие поля родителя (super().__init__(...)) и затем задать новые поля наследника, либо в другом методе, чтобы взять базовый результат и расширить его.

# 3. Что такое полиморфизм? Почему функция из задачи 2 работает на первый и второй класс?
# Полиморфизм — это способность разных классов отвечать на один и тот же вызов метода по-своему, исходя из своей реализации. В задаче 2 мы вызываем item.final_price() для каждого элемента списка: Python сам смотрит, объектом какого класса является item, и запускает нужный вариант метода final_price() — у еды проверяет срок годности, у одежды размер, у техники прибавляет доставку.