#### ИНКАПСУЛЯИЦИЯ И АБСТРАКЦИЯ 

price = 2000 ## изначальная цена 
print(price)

price = 2500 ## ценап которую мы перезаписали 
print(price)

# class OpenCart:
#     """Наша карта для пользования финансами"""
#     def __init__(self, owner: str, balance: int):
#         self.owner = owner
#         self.balance = balance

# our_money = OpenCart("Алишер", 10000)
# print("Изначальная сумма баланса на карте: ", our_money.balance)

# our_money.balance = -99999
# print("Карта после того как ввели изменения: ",our_money.balance)

class SafetyCart:
    """Как обезопасить свои деньги ---> """
    def __init__(self, owner: str, balance: int):
            self.owner = owner
            self._balance = balance ##### protected 

    @property ### декоратор
    def balance(self) -> int:
         return self._balance

    @balance.setter
    def balance(self, value: int) -> None:
        if value < 0:
            print("Нельзя прописывать отрицательный баланс он Запрещен!!")
            return
        self._balance = value

our_money = SafetyCart("Алишер", 10000)
print("Изначальная сумма баланса на карте: ", our_money._balance)

our_money.balance = -99999
print("Карта после того как ввели изменения: ",our_money._balance)


class BonusCart(SafetyCart):
     """Наследник от SafetyCart будет брать все данные и методы через super
     а также добавлять бонус к сумме"""

     def __init__(self, owner: str, balance: int = 10000, bonus: int = 500): ### базовые настройки
          super().__init__(owner, balance)
          self.bonus = bonus

     def add_bonus(self) -> None:
          self._balance += self.bonus
          print(f"[{self.owner}] Бонус +{self.bonus}! Баланс: {self._balance}$")

card = BonusCart(owner="АЗАМ")
card.balance = -500
card.add_bonus()


# Задание: класс Phone
class Phone:
    def __init__(self, brand: str):
        self.brand = brand
        self._battery = 100

    @property
    def battery(self) -> int:
        return self._battery

    @battery.setter
    def battery(self, value: int) -> None:
        if value < 0 or value > 100:
            print("Ошибка! Заряд должен быть от 0 до 100.")
            return
        self._battery = value

    def use(self, percent: int) -> None:
        if percent < 0:
            print("Ошибка! Процент не может быть отрицательным.")
            return
        self._battery = max(0, self._battery - percent)
        if self._battery == 0:
            print("Телефон выключился!")
        else:
            print(f"Осталось {self._battery}%")

    def charge(self, percent: int) -> None:
        if percent < 0:
            print("Ошибка! Процент не может быть отрицательным.")
            return
        self._battery = min(100, self._battery + percent)
        print(f"Стало {self._battery}%")

p = Phone("iPhone")
p.battery = 500      # Ошибка! Заряд должен остаться 100
p.use(40)            # Осталось 60%
p.charge(30)         # Стало 90%


#### Абстракция 

from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount: float):
        """Каждый класс-наследник обязан реализовать этот метод"""
        pass

class MBank(Payment):
    def pay(self, amount):
        print(f"[MBank] Оплата {amount} сом через банк")

class OptimaBank(Payment):
    def pay(self, amount):
        print(f"[OptimaBank] Оплата {amount} сом через банк")

class ABank(Payment):
    def pay(self, amount):
        print(f"[ABank] Оплата {amount} сом через банк")

class EldikBank(Payment):
    def pay(self, amount):
        print(f"[EldikBank] Оплата {amount} сом через банк")

pay_1 = MBank()
pay_2 = OptimaBank()
pay_3 = ABank()
pay_4 = EldikBank()

pay_1.pay(30000)
pay_2.pay(10000)
pay_3.pay(17878)
pay_4.pay(25300)


class Hero:
    def __init__(self, name, hp):
        self.name = name
        self._hp = hp          ## _ защищенное - protected: можно использовать в наследованиях
        self.__secret = "1234" ## __ private - скрыто от всех вмешательств (Наследование)

    @property ### декоратор
    def hp(self) -> int:
            return self._hp
    
    @hp.setter
    def hp(self, value: int) -> None:
        if value > 100 or value < 0:
            print(f"[Анти-Чит] {self.name}: злоумшыленное изменение здоровья {value} заблокирован!")
            return
        self._hp = value

class Warrior(Hero):
     def __init__(self, name, hp, armor):
          super().__init__(name, hp)
          self.armor = armor
          self.__secret = "Warrior-777" ## Не сотрет секрет родителя!

     def take_hit(self, damage):
          real_damage = max(0, damage - self.armor)
          self._hp = max(0, self._hp - real_damage)
          print(f" {self.name} получил урон {real_damage} урона (броня {self.armor}) Hp = {self._hp}")

w = Warrior("Артур", hp = 100, armor=10)
w.take_hit(55)
print("HP = ", w.hp)
w.hp = 999
print("HP после попытки чита:", w.hp)


"""
1. Что такое инкапсуляция? Зачем прятать данные внутри класса?
Инкапсуляция — это когда данные и методы работы с ними собраны в одном классе, а к самим данным закрывают прямой доступ, чтобы их нельзя было испортить как попало. Прячут их для защиты: например, чтобы баланс не стал -99999 или здоровье не ушло за пределы 0..100, а менялось только через проверку.

2. Чем отличаются name, _name и __name?
- name — обычный открытый атрибут, можно менять и читать откуда угодно.
- _name — protected по соглашению: подсказка, что поле внутреннее (для самого класса и наследников), хотя в Python напрямую трогать его технически можно.
- __name — приватное имя с name mangling: Python переименовывает его внутри в _ИмяКласса__name, чтобы не было случайных конфликтов в наследниках и нельзя было просто написать obj.__name снаружи.

3. Что делает @property, и зачем нужен сеттер?
@property позволяет обращаться к методу как к обычному свойству без скобок (например, p.battery). Сеттер (@battery.setter) срабатывает при присваивании (p.battery = 500) — благодаря ему можно сделать проверку значения перед записью и отсеять плохие данные.

4. Что такое абстрактный класс? Почему нельзя создать его объект?
Абстрактный класс (от ABC) — это как шаблон или правило для дочерних классов, в котором прописаны обязательные методы без готовой реализации. Создать объект самого абстрактного класса нельзя, потому что он не завершён: в нём нет реальной логики для абстрактных методов.

5. Что будет, если наследник не реализовал абстрактный метод?
Python не даст создать объект такого класса-наследника и выдаст TypeError, написав, что не реализован абстрактный метод.
""" 