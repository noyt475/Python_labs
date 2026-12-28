import subprocess
import sys
import time
from statistics import median


SCRIPT = "versions/v4_final/main_buffer.py"
DATA = "data/measurements_10m.txt"
OUTPUT = "output.txt"

BUFFER_SIZES = [
    4096,
    8192,
    16384,
    32768,
    65536
]

RUNS = 5


def main():
    for buffer_size in BUFFER_SIZES:
        times = []

        for _ in range(RUNS):
            start = time.perf_counter()

            subprocess.run(
                [
                    sys.executable,
                    SCRIPT,
                    DATA,
                    OUTPUT,
                    str(buffer_size)
                ],
                stdout=subprocess.DEVNULL,
                check=True
            )

            end = time.perf_counter()
            times.append((end - start) * 1000)

        print(
            f"Буфер {buffer_size // 1024} КБ: "
            f"{median(times):.2f} мс"
        )


if __name__ == "__main__":
    main()  