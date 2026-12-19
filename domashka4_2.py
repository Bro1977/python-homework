class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def __str__(self):
        return f"Температура: {self.celsius}°C"

    def __repr__(self):
        return f"Temp({self.celsius})"

    def __eq__(self, other):
        if not isinstance(other, Temperature):
            return False
        return self.celsius == other.celsius

    def __lt__(self, other):
        if isinstance(other, Temperature):
            return self.celsius < other.celsius
        return self.celsius < other

    def __gt__(self, other):
        if isinstance(other, Temperature):
            return self.celsius > other.celsius
        return self.celsius > other

    def __add__(self, other):
        if isinstance(other, Temperature):
            return Temperature(self.celsius + other.celsius)
        return Temperature(self.celsius + other)

    def __sub__(self, other):
        if isinstance(other, Temperature):
            return Temperature(self.celsius - other.celsius)
        return Temperature(self.celsius - other)

    def __mul__(self, number):
        return Temperature(self.celsius * number)

    @staticmethod
    def to_fahrenheit(celsius):
        return celsius * 9 / 5 + 32


mon = Temperature(-5)
tue = Temperature(3)
wed = Temperature(-5)

print(mon)
print(tue)
print([mon, tue])
print(mon == wed)
print(mon == tue)
print(tue > mon)
print(mon < tue)
print(mon + tue)
print(tue - mon)
print(tue * 2)
print(Temperature.to_fahrenheit(20))