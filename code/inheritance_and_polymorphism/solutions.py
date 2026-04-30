"""Solutions for the Inheritance and Polymorphism assignment."""

from __future__ import annotations

from math import pi


class Employee:
    def __init__(self, name: str, salary: float):
        self.name = name
        self.salary = salary

    def total_salary(self) -> float:
        return self.salary


class Manager(Employee):
    def __init__(self, name: str, salary: float, bonus: float):
        super().__init__(name, salary)
        self.bonus = bonus

    def total_salary(self) -> float:
        return self.salary + self.bonus


class Machine:
    def start(self):
        print("Machine started.")


class Printer(Machine):
    def start(self):
        print("Printer started printing...")


class Company:
    name = "TechCorp"


class Account:
    def __init__(self, owner: str, balance: float):
        self.owner = owner
        self.balance = float(balance)

    def deposit(self, amount: float):
        self.balance += amount

    def withdraw(self, amount: float):
        if amount > self.balance:
            raise ValueError("Insufficient balance.")
        self.balance -= amount


class SavingsAccount(Account):
    interest_rate = 0.05

    def add_interest(self):
        self.balance += self.balance * self.interest_rate


class Report:
    def generate(self):
        print("Generating report...")


class PDFReport(Report):
    def generate(self):
        print("Generating PDF report...")


class ExcelReport(Report):
    def generate(self):
        print("Generating Excel report...")


class Vehicle:
    def __init__(self, brand: str, model: str):
        self.brand = brand
        self.model = model

    def display(self):
        print(f"Brand: {self.brand} | Model: {self.model}")


class Car(Vehicle):
    pass


class ElectricCar(Car):
    def __init__(self, brand: str, model: str, battery: int):
        super().__init__(brand, model)
        self.battery = battery

    def display(self):
        print(f"Brand: {self.brand} | Model: {self.model} | Battery: {self.battery}%")


class Shape:
    def area(self):
        raise NotImplementedError

    def perimeter(self):
        raise NotImplementedError


class Rectangle(Shape):
    def __init__(self, length: float, width: float):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self):
        return round(3.14 * self.radius * self.radius, 2)

    def perimeter(self):
        return round(2 * 3.14 * self.radius, 2)


class Exporter:
    def export(self, data):
        print(f"Exporting data: {data}")


class CSVExporter(Exporter):
    def export(self, data):
        print("Exporting data as CSV...")


class JSONExporter(Exporter):
    def export(self, data):
        print("Exporting data as JSON...")


class XMLExporter(Exporter):
    def export(self, data):
        print("Exporting data as XML...")


class Vector:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __add__(self, other: "Vector") -> "Vector":
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector):
            return False
        return self.x == other.x and self.y == other.y

    def __repr__(self) -> str:
        return f"Vector({self.x}, {self.y})"


if __name__ == "__main__":
    m = Manager("Riya", 60000, 10000)
    print(m.total_salary())
