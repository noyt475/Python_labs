
import time
from statistics import median


STATIONS_LIST = [10, 50, 100, 200, 411]
VALUES = 1_000_000
RUNS = 5


class StationStats:
    __slots__ = ("min", "max", "total", "count")

    def __init__(self):
        self.min = float("inf")
        self.max = float("-inf")
        self.total = 0
        self.count = 0

    def update(self, value):
        if value < self.min:
            self.min = value
        if value > self.max:
            self.max = value
        self.total += value
        self.count += 1


for stations in STATIONS_LIST:
    for version in ("v1-dict", "v4-final"):
        times = []

        for run in range(RUNS):
            stats = {}
            start = time.perf_counter()

            for i in range(VALUES):
                station = i % stations
                value = (i % 1000 - 500) / 10

                if version == "v1-dict":
                    if station not in stats:
                        stats[station] = [
                            float("inf"), float("-inf"), 0, 0
                        ]

                    item = stats[station]

                    if value < item[0]:
                        item[0] = value
                    if value > item[1]:
                        item[1] = value

                    item[2] += value
                    item[3] += 1

                else:
                    try:
                        item = stats[station]
                    except KeyError:
                        stats[station] = StationStats()
                        item = stats[station]

                    item.update(value)

            times.append(
                (time.perf_counter() - start) * 1000
            )

        print(version, " Станций:", stations)
        print("Медианное время:", round(median(times), 2), "мс")
        print()
