import sys
from stats import StationStats

def main() -> None:
    if len(sys.argv) < 2:
        print("Ошибка: не указан путь к файлу.", file=sys.stderr)
        print("Использование: uv run main.py <путь_к_файлу> [путь_к_выходному_файлу]", file=sys.stderr)
        sys.exit(1) 

    file_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    stats = {}

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                station, temp_str = line.rsplit(";", 1)
                temp = float(temp_str)

                if station not in stats:
                    stats[station] = StationStats()
                
                stats[station].update(temp)
                
    except FileNotFoundError:
        print(f"Ошибка: файл '{file_path}' не найден.", file=sys.stderr)
        sys.exit(1) 

    sorted_stations = sorted(stats.keys())
    results = []

    for station in sorted_stations:
        # Метод __repr__ вернет нам готовую строку min;mean;max
        results.append(f"{station};{stats[station]!r}")

    if output_path:
        with open(output_path, "w", encoding="utf-8") as f:
            for res in results:
                f.write(res + "\n")
        print(f"Результат успешно сохранен в {output_path}")
    else:
        for res in results:
            print(res)

if __name__ == "__main__":
    main()