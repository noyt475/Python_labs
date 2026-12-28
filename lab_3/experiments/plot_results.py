import csv
from pathlib import Path
from statistics import median, mean, stdev

import matplotlib.pyplot as plt


root = Path(__file__).resolve().parent.parent
experiments = root / "experiments"
graphs = root / "graphs"

graphs.mkdir(exist_ok=True)




def read_data(filename):
    with open(filename, encoding="utf-8-sig") as file:
        return list(csv.DictReader(file, delimiter=";"))


def get_number(value):
    if value == "—" or value == "":
        return None
    return float(value.replace(",", "."))


data = read_data(experiments / "rezultaty_lab3.csv")

versions = [
    "Исходная версия (словарь)",
    "ООП и __slots__",
    "partition",
    "Итоговая версия"
]

names = ["v1", "v2", "v3", "v4"]
sizes = ["1 млн строк", "10 млн строк", "100 млн строк"]


times = {}
for version in versions:
    times[version] = {}

    for size in sizes:
        values = []

        for row in data:
            if (row["Вид измерения"] == "Основное время работы"
                    and row["Версия программы"] == version
                    and row["Объём данных"] == size):
                values.append(get_number(row["Время, мс"]))

        times[version][size] = values


medians = {}

for version in versions:
    medians[version] = {}

    for size in sizes:
        medians[version][size] = median(times[version][size])


# 1. Время работы версий

for i, version in enumerate(versions):
    average = [mean(times[version][size]) for size in sizes]
    error = [stdev(times[version][size]) for size in sizes]

    positions = [x + i * 0.2 for x in range(3)]

    plt.bar(positions, average, width=0.2, yerr=error, capsize=4,
            label=names[i])

plt.xticks([0.3, 1.3, 2.3], sizes)
plt.ylabel("Время, мс")
plt.title("Время работы разных версий")
plt.legend()

plt.tight_layout()
plt.savefig(graphs / "01_время.png")
plt.close()


# 2. Разброс времени запусков

values = [times[version]["10 млн строк"] for version in versions]

plt.boxplot(values, tick_labels=names)
plt.ylabel("Время, мс")
plt.title("Разброс времени запусков")
plt.tight_layout()
plt.savefig(graphs / "02_разброс.png")
plt.close()


# 3. Масштабирование

for i, version in enumerate(versions):
    values = [medians[version][size] for size in sizes]
    plt.plot([1, 10, 100], values, marker="o", label=names[i])

plt.xscale("log")
plt.yscale("log")
plt.xlabel("Количество строк, млн")
plt.ylabel("Время, мс")
plt.title("Масштабирование программы")
plt.legend()
plt.tight_layout()
plt.savefig(graphs / "03_масштабирование.png")
plt.close()


# 4. Сравнение версий при разном объёме данных

fig, axes = plt.subplots(1, 3, figsize=(13, 4))
for i, size in enumerate(sizes):
    values = [times[version][size] for version in versions]
    axes[i].boxplot(values, tick_labels=names)
    axes[i].set_title(size)
    axes[i].set_ylabel("Время, мс")

plt.tight_layout()
plt.savefig(graphs / "04_сравнение.png")
plt.close()


# 5. Влияние количества станций

stations = [10, 50, 100, 200, 411]
matrix = []

for version in [versions[0], versions[3]]:
    values = []

    for station in stations:
        value = None

        for row in data:
            if (row["Вид измерения"] == "Влияние числа станций"
                    and row["Версия программы"] == version
                    and row["Условия эксперимента"] == f"{station} станций"):
                value = get_number(row["Время, мс"])
                break

        values.append(value)

    matrix.append(values)
plt.imshow(matrix, aspect="auto", cmap="YlOrRd")
plt.colorbar(label="Время, мс")
plt.xticks(range(5), stations)
plt.yticks([0, 1], ["v1", "v4"])
plt.xlabel("Количество станций")
plt.title("Влияние количества станций")
plt.tight_layout()
plt.savefig(graphs / "05_станции.png")
plt.close()
# 6. Составные столбцы

names = ["v1", "v2", "v3", "v4"]

parsing = [2.978, 1.775, 1.556, 1.482]
stats_update = [0, 2.708, 2.715, 2.626]
dict_get = [0, 1.825, 1.814, 0]
rounding = [0, 1.260, 1.212, 1.218]
other = [8.103, 7.562, 7.494, 6.706]

plt.figure(figsize=(9, 5))

plt.bar(names, parsing, label="Разбор строки")
plt.bar(names, stats_update, bottom=parsing, label="Обновление статистики")

bottom = [parsing[i] + stats_update[i] for i in range(4)]
plt.bar(names, dict_get, bottom=bottom, label="Поиск станции")

bottom = [bottom[i] + dict_get[i] for i in range(4)]
plt.bar(names, rounding, bottom=bottom, label="Округление")

bottom = [bottom[i] + rounding[i] for i in range(4)]
plt.bar(names, other, bottom=bottom, label="Остальной код")

plt.title("Состав времени выполнения по версиям")
plt.xlabel("Версия программы")
plt.ylabel("Время, с")
plt.legend()
plt.tight_layout()
plt.savefig(graphs / "06_столбцы.png")
plt.close()

# 7. Время и память разных способов хранения
storage = []

for row in data:
    if row["Вид измерения"] == "Сравнение способов хранения":
        storage.append((
            get_number(row["Память, КБ"]),
            get_number(row["Время, мс"]),
            row["Условия эксперимента"]
        ))

for memory, time, name in storage:
    plt.scatter(memory, time, label=name)

plt.xlabel("Память, КБ")
plt.ylabel("Время, мс")
plt.title("Время и память способов хранения")
plt.legend()
plt.tight_layout()
plt.savefig(graphs / "07_память.png")
plt.close()

# 8. Загрузка CPU и использование памяти

fig, axes = plt.subplots(2, 1, figsize=(9, 7))

for version, filename in [
    ("v1", "resources_v1_dict.csv"),
    ("v4", "resources_v4_final.csv")
]:
    rows = read_data(experiments / filename)

    time_values = [get_number(row["Время, с"]) for row in rows]
    cpu = [get_number(row["Загрузка CPU, %"]) for row in rows]
    memory = [get_number(row["Память, МБ"]) for row in rows]

    axes[0].plot(time_values, cpu, label=version)
    axes[1].plot(time_values, memory, label=version)

axes[0].set_ylabel("Загрузка CPU, %")
axes[0].set_title("Загрузка процессора")
axes[0].legend()

axes[1].set_xlabel("Время, с")
axes[1].set_ylabel("Память, МБ")
axes[1].set_title("Использование памяти")
axes[1].legend()

plt.tight_layout()
plt.savefig(graphs / "08_cpu_memory.png")
plt.close()
# 9. Накопленное ускорение

base = medians[versions[0]]["10 млн строк"]
speedup = []

for version in versions:
    speedup.append(base / medians[version]["10 млн строк"])

plt.plot(names, speedup, marker="o")
plt.axhline(1, linestyle="--")
plt.ylabel("Ускорение относительно v1")
plt.title("Накопленное ускорение")
plt.tight_layout()
plt.savefig(graphs / "10_ускорение.png")
plt.close()
# 10. Подбор размера буфера

buffer_sizes = []
buffer_times = []

for row in data:
    if row["Вид измерения"] == "Подбор размера буфера":
        size = row["Условия эксперимента"].replace("Буфер ", "").replace(" КБ", "")
        buffer_sizes.append(int(size))
        buffer_times.append(get_number(row["Время, мс"]))

plt.plot(buffer_sizes, buffer_times, marker="o")
plt.xlabel("Размер буфера, КБ")
plt.ylabel("Время, мс")
plt.title("Подбор размера буфера")
plt.tight_layout()
plt.savefig(graphs / "11_буфер.png")
plt.close()



