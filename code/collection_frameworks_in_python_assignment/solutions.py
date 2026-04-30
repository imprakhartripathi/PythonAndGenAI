"""Solutions for the Collection Frameworks in Python assignment."""

from __future__ import annotations

from collections import Counter, OrderedDict, defaultdict, deque


def log_retention(logs, maxlen: int = 1000):
    return list(deque(logs, maxlen=maxlen))


def department_salary_totals(records):
    totals = defaultdict(int)
    for department, salary in records:
        totals[department] += salary
    return dict(totals)


def unique_visitors(visitor_ids):
    return len(set(visitor_ids))


def top_3_commands(commands):
    return Counter(commands).most_common(3)


def employee_skill_mapping(employee_skills):
    skills = defaultdict(list)
    for employee, skill_list in employee_skills.items():
        for skill in skill_list:
            skills[skill].append(employee)
    return dict(skills)


def access_log_alert(timestamps):
    return "Alert: Multiple login attempts detected" if len(timestamps) >= 3 else "No alert"


class CaseInsensitiveDict(dict):
    def __setitem__(self, key, value):
        super().__setitem__(key.lower(), value)

    def __getitem__(self, key):
        return super().__getitem__(key.lower())

    def get(self, key, default=None):
        return super().get(key.lower(), default)


def ordered_transactions(transactions):
    ordered = OrderedDict()
    for key, value in transactions:
        ordered[key] = value
    return ordered


def recursive_nested_dict_flattener(data, prefix=""):
    flat = {}
    for key, value in data.items():
        new_key = f"{prefix}.{key}" if prefix else key
        if isinstance(value, dict):
            flat.update(recursive_nested_dict_flattener(value, new_key))
        else:
            flat[new_key] = value
    return flat


def product_inventory_comparator(left: Counter, right: Counter):
    return left - right


def bidirectional_lookup(mapping):
    reverse = {value: key for key, value in mapping.items()}
    return mapping, reverse

