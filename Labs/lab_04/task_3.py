from collections import deque

def read_measurements(lines):
    for st in lines:
        if st:
            yield float(st)

def filter_range(values, minimum: float, maximum: float):
    for x in values:
        if not(x is None) and minimum <= x <= maximum:
            yield x

def moving_average(values, window_size: int):
    window = deque(maxlen=window_size)
    for x in values:
        window.append(x)
        if len(window) == window_size:
            yield sum(window) / window_size

raw_lines = ["10.0", "", "12.5", "100.0", "11.5", "13.0", "9.5"]
print(list(moving_average(filter_range(read_measurements(raw_lines), 12.5, 200.0), 3)))

print("== Дополнительная проверка ==")

def make_pipeline():
    return moving_average(
        filter_range(read_measurements(raw_lines), 9.0, 14.0),
        window_size=2
    )


pip1 = make_pipeline()
frst = next(pip1)
sec = next(pip1)
print("Первые два:", frst, sec)


oth = list(pip1)
print("Остальные:", oth)

another = list(pip1)
print("Новый обход:", another)

print(next(pip1, "Генератор все"))

pip2 = make_pipeline()
print("Новый:", list(pip2))
print("Старый:", list(pip1))

print("== Создание структур ==")

sqrs = [x * x for x in range (2, 21, 2)]
print("Квадраты нечетных чисел:", sqrs)

strs = ["my", "name", "is", "Jonny", "Silverhand", "", "", "my", "Arasaka", "burn"]
lens = {len(s) for s in strs if s}
print("Множество длинн строк:", lens)

sqrs_dict = {n: n * n for n in range(1, 11)}
print("Словарь квадратов", sqrs_dict)

big_sqrs = sum(x * x for x in range(1, 100000000))
print("Сумма квадратов:", big_sqrs)

print("== Еще генераторы ==")

def take(n, iterable):
    cnt = 0
    for x in iterable:
        yield x
        cnt += 1
        if cnt >= n:
            return

def drop(n, iterable):
    it = iter(iterable)
    for i in range(n):
        try:
            next(it)
        except StopIteration:
            return
    yield from it

def batch(iterable, size):
    it = iter(iterable)
    while True:
        bskt = []
        for x in it:
            bskt.append(x)
            if len(bskt) == size:
                break
        if not bskt:
            return
        yield bskt

pip3 = make_pipeline()

batches = batch(drop(1, pip3), 2)
print("Пример конвейера:", list(batches))

print("== Сравнение памяти ==")

import tracemalloc

def make_data(n):
    for i in range(n):
        yield f"{i % 100}.5"

n = 100000
size = 100

def laz():
    strs = make_data(n)
    values = read_measurements(strs)
    values = filter_range(values, 5.0, 95.0)
    values = moving_average(values, 5)
    values = drop(10, values)
    values = take(50000, values)

    res = 0
    for x in batch(values, size):
        res += len(x)
    return res

def base():
    strs = make_data(n)
    res1 = list(read_measurements(strs))
    res2 = list(filter_range(res1, 5.0, 95.0))
    res3 = list(moving_average(res2, 5))
    res4 = list(drop(10, res3))
    res5 = list(take(50_000, res4))
    bskts = list(batch(res5, size))

    res = 0
    for x in bskts:
        res += len(x)
    return res

def meas(func):
    tracemalloc.start()
    res = func()
    cur, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return res, peak

res, peak = meas(laz)
print(f"Конвейер: результат --> {res} пик --> {peak / 1024:.1f} КБ")

res, peak = meas(base)
print(f"Списки: результат --> {res} пик --> {peak / 1024:.1f} КБ")
