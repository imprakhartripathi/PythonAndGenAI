"""Solutions for the Concurrency and Parallelism assignment."""

from __future__ import annotations

import asyncio
import math
import threading
import time
from multiprocessing import Pool, Process, Queue
from pathlib import Path
from typing import Iterable, Sequence


def threaded_timer(interval: float = 2.0, repeats: int = 2) -> None:
    """Print a status message from a worker thread at fixed intervals."""

    def worker():
        for _ in range(repeats):
            print("System alive...")
            if interval:
                time.sleep(interval)

    thread = threading.Thread(target=worker)
    thread.start()
    thread.join()


def safe_shared_counter(thread_count: int = 5, increments_per_thread: int = 1000) -> int:
    counter = {"value": 0}
    lock = threading.Lock()

    def worker():
        for _ in range(increments_per_thread):
            with lock:
                counter["value"] += 1

    threads = [threading.Thread(target=worker) for _ in range(thread_count)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return counter["value"]


def _factorial(number: int) -> int:
    return math.factorial(number)


def parallel_factorial_calculator(numbers: Sequence[int]) -> list[int]:
    with Pool() as pool:
        return pool.map(_factorial, numbers)


async def _download_dataset(name: str, delay: float = 0.01) -> str:
    print(f"Downloading {name}...")
    await asyncio.sleep(delay)
    return name


async def async_file_downloader(datasets: Sequence[str]) -> str:
    await asyncio.gather(*[_download_dataset(dataset) for dataset in datasets])
    return "All downloads complete."


def _process_file(name: str) -> str:
    return f"Processed {name}"


def process_pool_computation(files: Sequence[str]) -> list[str]:
    with Pool() as pool:
        return pool.map(_process_file, files)


def concurrent_database_queries(databases: Sequence[str]) -> str:
    def worker(database_name: str):
        print(f"Querying {database_name}...")

    threads = [threading.Thread(target=worker, args=(database,)) for database in databases]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return "All queries completed."


def _order_worker(queue: Queue):
    while True:
        order = queue.get()
        if order is None:
            break
        print(f"Processed {order}")


def distributed_order_processor(orders: Sequence[str]) -> None:
    queue: Queue = Queue()
    process = Process(target=_order_worker, args=(queue,))
    process.start()
    for order in orders:
        queue.put(order)
    queue.put(None)
    process.join()


async def async_task_orchestrator() -> None:
    async def task_a():
        await asyncio.sleep(0)
        print("Task A completed.")

    async def task_b():
        print("Task B started.")
        await asyncio.sleep(0)
        print("Task B completed.")

    await task_a()
    await task_b()


def _clean_and_merge(path: str) -> str:
    return Path(path).stem


def parallel_data_aggregator(file_names: Sequence[str]) -> str:
    with Pool() as pool:
        pool.map(_clean_and_merge, file_names)
    return "All data merged successfully."


if __name__ == "__main__":
    print(safe_shared_counter())
