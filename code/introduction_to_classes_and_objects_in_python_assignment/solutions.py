"""Solutions for the Introduction to Classes and Objects assignment."""

from __future__ import annotations


class Vehicle:
    def __init__(self, brand: str, model: str):
        self.brand = brand
        self.model = model

    def display(self):
        print(f"Brand: {self.brand}, Model: {self.model}")


class Temperature:
    @staticmethod
    def to_celsius(fahrenheit: float) -> float:
        return (fahrenheit - 32) * 5 / 9

    @staticmethod
    def to_fahrenheit(celsius: float) -> float:
        return celsius * 9 / 5 + 32


class Employee:
    count = 0

    def __init__(self, name: str):
        self.name = name
        Employee.count += 1


class Student:
    def __init__(self, name: str):
        self.name = name
        self.attendance = "Absent"

    def mark_present(self):
        self.attendance = "Present"

    def mark_absent(self):
        self.attendance = "Absent"


class Product:
    def __init__(self, name: str, price: float, stock: int = 0):
        self.name = name
        self.price = price
        self.stock = stock

    def add_stock(self, quantity: int):
        self.stock += quantity

    def sell(self, quantity: int):
        self.stock -= quantity


class Invoice:
    def __init__(self, client_name: str, amount: float):
        self.client_name = client_name
        self.amount = amount

    def generate_invoice(self):
        return f"Invoice for {self.client_name} | Amount: {self.amount}"


class LoanApplicant:
    def __init__(self, name: str, salary: float, credit_score: int):
        self.name = name
        self.salary = salary
        self.credit_score = credit_score

    def is_eligible(self):
        return self.salary > 50000 and self.credit_score > 700


class ExpenseTracker:
    def __init__(self):
        self.transactions = []

    def add_expense(self, amount: float):
        self.transactions.append(amount)

    def total_expense(self):
        return sum(self.transactions)


class EmployeeHierarchy:
    def __init__(self, name: str, department: str):
        self.name = name
        self.department = department


class Manager(EmployeeHierarchy):
    def __init__(self, name: str, department: str, team_size: int):
        super().__init__(name, department)
        self.team_size = team_size

    def display(self):
        print(f"Manager: {self.name} | Department: {self.department} | Team Size: {self.team_size}")

