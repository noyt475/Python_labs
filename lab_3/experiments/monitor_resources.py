import csv
import subprocess
import sys
import time
from pathlib import Path

import psutil


ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "measurements_10m.txt"


def get_processes(main_process):
    processes = [main_process]

    try:
        processes.extend(main_process.children(recursive=True))
    except psutil.NoSuchProcess:
        pass

    return processes


def monitor(version):
    program = ROOT / "versions" / version / "main.py"
    output = ROOT / f"output_monitor_{version}.txt"
    result = ROOT / "experiments" / f"resources_{version}.csv"

    command = [sys.executable, str(program), str(DATA), str(output)]
    process = subprocess.Popen(command)
    main_process = psutil.Process(process.pid)

    samples = []
    previous_cpu = {}
    previous_time = time.time()
    start = previous_time

    while process.poll() is None:
        current_cpu = {}
        memory = 0

        for p in get_processes(main_process):
            try:
                cpu_times = p.cpu_times()
                current_cpu[p.pid] = cpu_times.user + cpu_times.system
                memory += p.memory_info().rss
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass

        current_time = time.time()
        elapsed = current_time - previous_time

        cpu_delta = 0

        for pid, cpu_time in current_cpu.items():
            old_cpu = previous_cpu.get(pid, cpu_time)
            cpu_delta += max(0, cpu_time - old_cpu)

        cpu_percent = cpu_delta / elapsed * 100 if elapsed > 0 else 0

        samples.append([
            round(current_time - start, 2),
            round(cpu_percent, 1),
            round(memory / 1024 / 1024, 2)
        ])

        previous_cpu = current_cpu
        previous_time = current_time

        time.sleep(0.2)

    with open(result, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerow(["Время, с", "Загрузка CPU, %", "Память, МБ"])
        writer.writerows(samples)

    if samples:
        peak_memory = max(row[2] for row in samples)
        average_cpu = sum(row[1] for row in samples) / len(samples)

        print(f"\nВерсия: {version}")
        print(f"Время работы: {time.time() - start:.2f} с")
        print(f"Средняя загрузка CPU: {average_cpu:.1f}%")
        print(f"Пиковая память: {peak_memory:.2f} МБ")
        print(f"Результаты сохранены: {result}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Использование: python monitor_resources.py v1_dict")
        sys.exit(1)

    monitor(sys.argv[1])