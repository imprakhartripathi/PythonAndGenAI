"""Solutions for the Collection Frameworks in Python question bank."""

from __future__ import annotations

from collections import Counter, OrderedDict, defaultdict, deque, namedtuple


def deque_log_retention(logs, maxlen: int = 1000):
    return list(deque(logs, maxlen=maxlen))


def department_salary_aggregation(records):
    totals = defaultdict(int)
    for department, salary in records:
        totals[department] += salary
    return dict(totals)


def unique_visitor_tracker(visitor_ids):
    return len(set(visitor_ids))


def top_used_commands(commands, n: int = 3):
    return Counter(commands).most_common(n)


def employee_skill_mapping(skills_map):
    result = defaultdict(list)
    for employee, skills in skills_map.items():
        for skill in skills:
            result[skill].append(employee)
    return dict(result)


def access_log_time_window(timestamps):
    return "Alert: Multiple login attempts detected" if len(timestamps) >= 3 else "No alert"


class CaseInsensitiveDict(dict):
    def __setitem__(self, key, value):
        super().__setitem__(key.lower(), value)

    def __getitem__(self, key):
        return super().__getitem__(key.lower())


def ordered_transaction_processor(transactions):
    return OrderedDict(transactions)


def recursive_nested_dictionary_flattener(data, prefix=""):
    flat = {}
    for key, value in data.items():
        new_key = f"{prefix}.{key}" if prefix else key
        if isinstance(value, dict):
            flat.update(recursive_nested_dictionary_flattener(value, new_key))
        else:
            flat[new_key] = value
    return flat


def inventory_comparator(left, right):
    return left - right


def bidirectional_lookup_table(mapping):
    return mapping, {value: key for key, value in mapping.items()}


def frequency_based_cache_eviction(capacity: int, sequence):
    counts = Counter()
    cache = []
    for item in sequence:
        counts[item] += 1
        if item not in cache:
            cache.append(item)
        if len(cache) > capacity:
            cache.sort(key=lambda entry: (counts[entry], cache.index(entry)))
            cache.pop(0)
    return f"Evicted: {sequence[-1]}" if sequence else "Evicted: None"


Transaction = namedtuple("Transaction", ["id", "amount", "time"])


def unique_word_extraction_from_file(text: str):
    return sorted(set(text.split()))


def rotating_customer_queue(customers, rotate: int):
    dq = deque(customers)
    dq.rotate(rotate)
    return list(dq)


def deep_merge_dictionaries(*dicts):
    result = {}
    for current in dicts:
        for key, value in current.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = deep_merge_dictionaries(result[key], value)
            else:
                result[key] = value
    return result


def immutable_employee_records(record):
    return record


def word_frequency_equalizer(text: str):
    counts = Counter(text.split())
    if not counts:
        return {}
    minimum = min(counts.values())
    return {word: minimum for word in counts}


def configuration_change_tracker(before: dict, after: dict):
    before_keys = set(before)
    after_keys = set(after)
    added = after_keys - before_keys
    removed = before_keys - after_keys
    modified = {key for key in before_keys & after_keys if before[key] != after[key]}
    return {"added": added, "removed": removed, "modified": modified}


def recursive_set_combiner(items):
    result = set()
    for item in items:
        if isinstance(item, set):
            result |= recursive_set_combiner(item)
        else:
            result.add(item)
    return result


def recursive_graph_traversal(graph, start):
    visited = []

    def dfs(node):
        if node in visited:
            return
        visited.append(node)
        for neighbor in graph.get(node, set()):
            dfs(neighbor)

    dfs(start)
    return visited


def rolling_metrics_calculation(values, window_size: int):
    dq = deque(maxlen=window_size)
    averages = []
    for value in values:
        dq.append(value)
        averages.append(sum(dq) / len(dq))
    return averages

