"""Solutions for the Python and Data Types assignment."""

from __future__ import annotations

from collections import defaultdict
from statistics import mean


def variable_types(name, age, salary):
    return {"name": type(name).__name__, "age": type(age).__name__, "salary": type(salary).__name__}


def convert_temperature_from_string(temp_value: str):
    celsius = float(temp_value)
    fahrenheit = (celsius * 9 / 5) + 32
    return celsius, fahrenheit


def top_languages_sentence(languages):
    return f"I like {languages[0]}, {languages[1]}, and {languages[2]}."


def calculate_final_price(product_name: str, price: float, discount_rate: float) -> float:
    return price - (price * discount_rate / 100)


def retrieve_employee_by_id(employee_data: dict[int, dict], emp_id: int):
    return employee_data.get(emp_id)


def average_sales(sales):
    return round(mean(sales), 2)


def highest_branch_revenue(monthly_revenue: dict[str, list[float]]) -> str:
    return max(monthly_revenue.items(), key=lambda item: sum(item[1]))[0]


def csv_like_statistics(values: str):
    numbers = [int(value.strip()) for value in values.split(",") if value.strip()]
    return round(sum(numbers) / len(numbers), 2), max(numbers)


def employees_by_department(departments: dict[str, dict], target_department: str):
    return list(departments.get(target_department, {}).values())

