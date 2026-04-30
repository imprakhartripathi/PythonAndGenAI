"""Solutions for the Advanced Data Structures assignment."""

from __future__ import annotations

from collections import OrderedDict, deque
import heapq
from typing import Iterable, Sequence


class BrowserHistory:
    def __init__(self):
        self.back_stack: list[str] = []
        self.forward_stack: list[str] = []
        self.current = None

    def visit(self, page: str):
        if self.current is not None:
            self.back_stack.append(self.current)
        self.current = page
        self.forward_stack.clear()

    def back(self):
        if self.back_stack:
            self.forward_stack.append(self.current)
            self.current = self.back_stack.pop()
        return self.current

    def forward(self):
        if self.forward_stack:
            self.back_stack.append(self.current)
            self.current = self.forward_stack.pop()
        return self.current


def set_intersection(left: set[str], right: set[str]) -> set[str]:
    return left & right


def merge_dictionary_values(first: dict[str, int], second: dict[str, int]) -> dict[str, int]:
    merged = dict(first)
    for key, value in second.items():
        merged[key] = merged.get(key, 0) + value
    return merged


class PriorityBookingSystem:
    def __init__(self):
        self.priority_queue: list[tuple[int, str]] = []
        self.regular_queue: deque[str] = deque()

    def add_booking(self, customer: str, priority: int):
        if priority <= 1:
            heapq.heappush(self.priority_queue, (priority, customer))
        else:
            self.regular_queue.append(customer)

    def process_next(self):
        if self.priority_queue:
            _, customer = heapq.heappop(self.priority_queue)
            return f"Processing {customer}"
        if self.regular_queue:
            customer = self.regular_queue.popleft()
            return f"Processing {customer}"
        return "No bookings."


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache: OrderedDict[str, object] = OrderedDict()

    def get(self, key: str):
        if key not in self.cache:
            return None
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key: str, value=None):
        self.cache[key] = key if value is None else value
        self.cache.move_to_end(key)
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)

    def current_keys(self) -> list[str]:
        return list(self.cache.keys())


def schedule_tasks(tasks: Sequence[tuple[int, str]]) -> list[str]:
    heap = list(tasks)
    heapq.heapify(heap)
    return [f"Processing: {heapq.heappop(heap)[1]}" for _ in range(len(heap))]


def format_graph(adjacency_list: dict[str, list[str]]) -> list[str]:
    return [f"{node} -> {', '.join(neighbors)}" for node, neighbors in adjacency_list.items()]


def allocate_orders(orders: Sequence[tuple[int, int, str]]) -> list[tuple[int, int, str]]:
    heap = list(orders)
    heapq.heapify(heap)
    return [heapq.heappop(heap) for _ in range(len(heap))]


class MinStack:
    def __init__(self):
        self.stack: list[int] = []
        self.min_stack: list[int] = []

    def push(self, value: int):
        self.stack.append(value)
        if not self.min_stack or value <= self.min_stack[-1]:
            self.min_stack.append(value)

    def pop(self):
        if not self.stack:
            return None
        value = self.stack.pop()
        if value == self.min_stack[-1]:
            self.min_stack.pop()
        return value

    def get_min(self):
        return self.min_stack[-1] if self.min_stack else None


if __name__ == "__main__":
    browser = BrowserHistory()
    for page in ["A", "B", "C"]:
        browser.visit(page)
    browser.back()
    browser.forward()
    print(f"Current Page: {browser.current}")
