Генерация ответа: uv run main.py <Откуда брать данные> <Куда записать данные>
Проверка по эталону: uv run data/check.py <Эталон> <Ответ из main.py>
Генерация файла со строками: uv run data/generate_measurements.py <Сколько строк сгенерировать> -o <Куда сохранить>

Measure-Command { uv run main.py data/measurements_100k.txt output_100k.txt }
10m:
lab_1: 6s 221ms ||| ООП Mlseconds : 5379.9543 ||| 2 оптмз: Mlseconds : 4713.378 ||| 3 оптимиз: Mlseconds : 4563.7776
100m:
lab_1: Mlseconds : 61231 ||| ООП Mlseconds : 53190.4423 |||  2 оптмз: Mlseconds : 45933.8423 ||| 3 оптимиз: Mlseconds : 43833.4963


uv run python -m cProfile -s tottime main.py data/measurements_100k.txt 

Профилирование исходной версии: 
         20034468 function calls in 11.998 seconds

   Ordered by: internal time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    8.905    8.905   11.998   11.998 main_lab1.py:3(main)
 10000000    1.671    0.000    1.671    0.000 {method 'rsplit' of 'str' objects}
 10000000    1.335    0.000    1.335    0.000 {method 'strip' of 'str' objects}
    16817    0.060    0.000    0.060    0.000 {built-in method _codecs.utf_8_decode}
      411    0.011    0.000    0.011    0.000 {built-in method builtins.print}

from line_profiler import profile
@profile 
$env:LINE_PROFILE=1; uv run main.py data/measurements_100k.txt output.txt   

Line #      Hits         Time  Per Hit   % Time  Line Contents
==============================================================
     5                                           @profile
     6                                           def main() -> None:
     7         1          2.1      2.1      0.0      if len(sys.argv) < 2:
     8                                                   print("Ошибка: не указан путь к файлу.", file=sys.stderr)
     9                                                   print("Использование: uv run main.py <путь_к_файлу> [путь_к_выходному_файлу]", file=sys.stderr)
    10                                                   sys.exit(1) 
    11                                           
    12         1          1.1      1.1      0.0      file_path = sys.argv[1]
    13         1          0.8      0.8      0.0      output_path = sys.argv[2] if len(sys.argv) > 2 else None
    14         1          0.6      0.6      0.0      stats = {}
    15                                           
    16         1          0.5      0.5      0.0      try:
    17         2        396.8    198.4      0.0          with open(file_path, "r", encoding="utf-8") as file:
    18  10000001    3691420.3      0.4      9.8              for line in file:
    19  10000000    3007203.7      0.3      8.0                  line = line.strip()
    20  10000000    2518018.2      0.3      6.7                  if not line:
    21                                                               continue
    22                                           
    23  10000000    3891254.0      0.4     10.4                  station, temp_str = line.rsplit(";", 1)
    24  10000000    4239068.3      0.4     11.3                  temp = float(temp_str)
    25                                           
    26  10000000    3479353.3      0.3      9.3                  st = stats.get(station)
    27  10000000    2519027.0      0.3      6.7                  if st is None:
    28       411       1110.3      2.7      0.0                      st = StationStats()
    29       411        140.6      0.3      0.0                      stats[station] = st
    30  10000000   14166650.7      1.4     37.8                  st.update(temp)
    31                                                           
    32                                               except FileNotFoundError:
    33                                                   print(f"Ошибка: файл '{file_path}' не найден.", file=sys.stderr)
    34                                                   sys.exit(1) 
    35                                           
    36         1         65.9     65.9      0.0      sorted_stations = sorted(stats.keys())
    37         1          1.0      1.0      0.0      results = []
    38                                           
    39       412        112.4      0.3      0.0      for station in sorted_stations:
    40       411        973.9      2.4      0.0          results.append(f"{station};{stats[station]!r}")
    41                                           
    42         1          0.9      0.9      0.0      if output_path:
    43         2        655.7    327.9      0.0          with open(output_path, "w", encoding="utf-8") as f:
    44       412        106.3      0.3      0.0              for res in results:
    45       411        357.8      0.9      0.0                  f.write(res + "\n")
    46         1         84.3     84.3      0.0          print(f"Результат успешно сохранен в {output_path}")
    47                                               else:
    48                                                   for res in results:
    49                                                       print(res)
     37.52 seconds - C:\Users\hbfgvbngfg\Documents\VS code labs\lab_2\main.py:5 - main


     Line #      Hits         Time  Per Hit   % Time  Line Contents
==============================================================
    10                                               @profile    
    11                                               def update(self, value: float) -> None:
    12   8388608    3255490.8      0.4     28.3          if value < self._min:
    13      4248       1204.8      0.3      0.0              self._min = value
    14   8388608    2517468.9      0.3     21.9          if value > self._max:
    15      4286       1162.3      0.3      0.0              self._max = value
    16   8388608    2805615.4      0.3     24.4          self._sum += value
    17   8388608    2939554.0      0.4     25.5          self._count += 1

 11.52 seconds - C:\Users\hbfgvbngfg\Documents\VS code labs\lab_2\stats.py:10 - StationStats.update