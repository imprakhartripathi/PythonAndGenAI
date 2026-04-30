"""Solutions for the Functions in Python assignment."""

from __future__ import annotations

import os
import time
from functools import wraps


def calculate_net_salary(gross, tax_rate):
    return gross - (gross * tax_rate / 100)


def format_message(message: str) -> str:
    border = "-" * 40
    return f"{border}{message}{border}"


def reverse_words(sentence: str) -> str:
    return " ".join(word[::-1] for word in sentence.split())


def normalize_names(name_list):
    return [name.strip().lower() for name in name_list]


def load_config(config: dict, key, default_value=None):
    return config.get(key, default_value)


def measure_time(func):
    start = time.perf_counter()
    result = func()
    elapsed = time.perf_counter() - start
    print(f"Execution time: {elapsed:.6f}s")
    return result


def scan_directory(path: str):
    files = []
    for root, _, filenames in os.walk(path):
        for filename in filenames:
            files.append(os.path.join(root, filename))
    return files


def invoke(command_name, commands_dict):
    return commands_dict[command_name]()


def generate_fibonacci(n: int):
    if n <= 0:
        return []
    if n == 1:
        return [0]
    sequence = [0, 1]
    while len(sequence) < n:
        sequence.append(sequence[-1] + sequence[-2])
    return sequence

