import sys
from stats import StationStats


def main() -> None:
    if len(sys.argv) < 2:
        print(
            "Ошибка: не указан путь к файлу.",
            file=sys.stderr
        )
        sys.exit(1)

    file_path = sys.argv[1]

    output_path = None
    if len(sys.argv) > 2:
        output_path = sys.argv[2]

    buffer_size = -1
    if len(sys.argv) > 3:
        buffer_size = int(sys.argv[3])

    stats = {}

    try:
        with open(
            file_path,
            "r",
            encoding="utf-8",
            buffering=buffer_size
        ) as file:

            for line in file:
                station, _, temp_str = line.partition(";")
                temp = float(temp_str)

                try:
                    st = stats[station]
                except KeyError:
                    st = StationStats()
                    stats[station] = st

                st.update(temp)

    except FileNotFoundError:
        print(
            f"Ошибка: файл '{file_path}' не найден.",
            file=sys.stderr
        )
        sys.exit(1)

    sorted_stations = sorted(stats.keys())
    results = []

    for station in sorted_stations:
        result = f"{station};{stats[station]!r}"
        results.append(result)

    if output_path:
        with open(
            output_path,
            "w",
            encoding="utf-8"
        ) as file:
            for result in results:
                file.write(result + "\n")

        print(
            f"Результат успешно сохранен в {output_path}"
        )
    else:
        for result in results:
            print(result)


if __name__ == "__main__":
    main()
