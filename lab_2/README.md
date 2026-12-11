Генерация ответа: uv run main.py <Откуда брать данные> <Куда записать данные>
Проверка по эталону: uv run data/check.py <Эталон> <Ответ из main.py>
Генерация файла со строками: uv run data/generate_measurements.py <Сколько строк сгенерировать> -o <Куда сохранить>

Measure-Command { uv run main.py data/measurements_100k.txt output_100k.txt }



uv run python -m cProfile -s tottime main.py data/measurements_100k.txt output.txt
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.093    0.093    0.158    0.158 main.py:4(main)
   100000    0.017    0.000    0.017    0.000 {method 'rsplit' of 'str' objects}
   100003    0.017    0.000    0.017    0.000 {method 'get' of 'dict' objects}
   100000    0.013    0.000    0.013    0.000 stats.py:9(update)
   100000    0.013    0.000    0.013    0.000 {method 'strip' of 'str' objects}


from line_profiler import profile
@profile 
$env:LINE_PROFILE=1; uv run main.py data/measurements_100k.txt output.txt   

Timer unit: 1e-07 s

Total time: 0.379628 s
File: C:\Users\hbfgvbngfg\Documents\VS code labs\lab_2\main.py
Function: main at line 5

Line #      Hits         Time  Per Hit   % Time  Line Contents
==============================================================
     5                                           @profile 
     6                                           def main() -> None:
     7         1         24.0     24.0      0.0      if len(sys.argv) < 2:
     8                                                   print("Ошибка: не указан путь к файлу.", file=sys.stderr)
     9                                                   print("Использование: uv run main.py <путь_к_файлу> [путь_к_выходному_файлу]", file=sys.stderr)
    10                                                   sys.exit(1) 
    11                                           
    12         1         10.0     10.0      0.0      file_path = sys.argv[1]
    13         1          8.0      8.0      0.0      output_path = sys.argv[2] if len(sys.argv) > 2 else None
    14         1          3.0      3.0      0.0      stats = {}
    15                                           
    16         1          2.0      2.0      0.0      try:
    17         2       1747.0    873.5      0.0          with open(file_path, "r", encoding="utf-8") as file:
    18    100001     377989.0      3.8     10.0              for line in file:
    19    100000     298200.0      3.0      7.9                  line = line.strip()
    20    100000     250736.0      2.5      6.6                  if not line:
    21                                                               continue
    22                                           
    23    100000     393298.0      3.9     10.4                  station, temp_str = line.rsplit(";", 1)
    24    100000     417247.0      4.2     11.0                  temp = float(temp_str)
