import time
import tracemalloc
from dataclasses import dataclass
from statistics import median


STATIONS = 411
VALUES = 1000000
RUNS = 5


class NormalStats:
    def __init__(self):
        self.min = float("inf")
        self.max = float("-inf")
        self.total = 0
        self.count = 0


class SlotsStats:
    __slots__ = ("min", "max", "total", "count")

    def __init__(self):
        self.min = float("inf")
        self.max = float("-inf")
        self.total = 0
        self.count = 0


@dataclass
class DataStats:
    min: float = float("inf")
    max: float = float("-inf")
    total: float = 0
    count: int = 0


for kind in ("dict", "class", "slots", "dataclass"):
    times = []

    for run in range(RUNS):
        if kind == "dict":
            stats = {
                i: [float("inf"), float("-inf"), 0, 0]
                for i in range(STATIONS)
            }
        elif kind == "class":
            stats = {
                i: NormalStats()
                for i in range(STATIONS)
            }
        elif kind == "slots":
            stats = {
                i: SlotsStats()
                for i in range(STATIONS)
            }
        else:
            stats = {
                i: DataStats()
                for i in range(STATIONS)
            }

        start = time.perf_counter()

        for i in range(VALUES):
            station = i % STATIONS
            value = (i % 1000 - 500) / 10

            if kind == "dict":
                item = stats[station]
                if value < item[0]:
                    item[0] = value
                if value > item[1]:
                    item[1] = value
                item[2] += value
                item[3] += 1
            else:
                item = stats[station]
                if value < item.min:
                    item.min = value
                if value > item.max:
                    item.max = value
                item.total += value
                item.count += 1

        times.append((time.perf_counter() - start) * 1000)

    tracemalloc.start()

    if kind == "dict":
        stats = {
            i: [float("inf"), float("-inf"), 0, 0]
            for i in range(STATIONS)
        }
    elif kind == "class":
        stats = {i: NormalStats() for i in range(STATIONS)}
    elif kind == "slots":
        stats = {i: SlotsStats() for i in range(STATIONS)}
    else:
        stats = {i: DataStats() for i in range(STATIONS)}

    memory = tracemalloc.get_traced_memory()[1] / 1024
    tracemalloc.stop()

    print(kind)
    print("Среднее время:", round(median(times), 2), "мс")
    print("Память:", round(memory, 2), "КБ")
    print()
