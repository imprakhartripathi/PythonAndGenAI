"""Solutions for the Conditional and Iterative Statements assignment."""

from __future__ import annotations


def even_or_odd(number: int) -> str:
    return "Even" if number % 2 == 0 else "Odd"


def print_departments(departments):
    for department in departments:
        print(department)


def countdown():
    for number in range(10, 0, -1):
        print(number)
    print("Blast Off!")


def below_target_days(values, target: int = 100):
    result = []
    for index, production in enumerate(values, start=1):
        if production < target:
            result.append(f"Day {index}: {production} units (below target)")
    return result


def attendance_validator(attendance_percent: int) -> str:
    if attendance_percent >= 90:
        return "Excellent"
    if 75 <= attendance_percent <= 89:
        return "Satisfactory"
    return "Poor"


def odd_numbers_skip_multiples_of_five():
    values = []
    for number in range(1, 31):
        if number % 2 == 0 or number % 5 == 0:
            continue
        values.append(number)
    return values


def process_orders(statuses):
    result = []
    for status in statuses:
        if status == "Failed":
            result.append("Processing stopped due to Failed status.")
            break
        result.append(f"Processing order: {status}")
    return result


def count_above_18(ages):
    return sum(1 for age in ages if age > 18)


def compound_interest(principal: float, rate: float, years: int):
    values = []
    amount = principal
    for year in range(1, years + 1):
        amount *= 1 + rate / 100
        values.append(f"Year {year}: {round(amount, 2)}")
    return values

