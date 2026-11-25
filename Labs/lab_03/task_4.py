def arithmetic_mean(values: list[float]) -> float:
    if not values:
        return None
    return sum(values) / len(values)


def normalize_name(name: str) -> str:
    name_new = name.lower().split()
    if not name:
        return ""
    return " ".join(s[0].upper() + s[1:] for s in name_new)

def build_report(
    student: str,
    results: list[int],
    *,
    precision: int = 2,
    prefix: str = "Результат",
) -> str:
    if precision < 0:
        return ""
    name = normalize_name(student)
    if not results:
        return f"{prefix}: {name} - нет результатов"
    mean = arithmetic_mean(results)
    return f"{prefix}: {name} - среднее значение {mean:.{precision}f}, всего оценок {len(results)}" 


def collect_tags(*tags: str, lowercase: bool = True) -> tuple[str, ...]:
    if not tags:
        return ()
    new = {s.strip().lower() if lowercase else s.strip() for s in tags}
    new.discard("")
    return tuple(new)

print("========== Test arithmetic_mean ==========")
assert arithmetic_mean([]) is None
assert arithmetic_mean([1, 2, 3]) == 2
assert arithmetic_mean([1]) == 1
print("All clear")

print("========== Test normalize_name ==========")
assert normalize_name("   ") == ""
assert normalize_name("УИЛЬЯМ ДЕФО") == "Уильям Дефо"
assert normalize_name("УиЛьяМ   ДЕФо  ") == "Уильям Дефо"
print("All clear")

print("========== Test build_report ==========")
assert build_report("Том Йорк", [5, 4, 5], precision=1, prefix="РЕЗУЛЬТАТ") == "РЕЗУЛЬТАТ: Том Йорк - среднее значение 4.7, всего оценок 3"
assert build_report("том    ЙорК", [5, 4, 5], precision=-1) == ""
assert build_report("У МеНя", []) == "Результат: У Меня - нет результатов"
print("All clear")

print("========== Test collect_tags ==========")
assert collect_tags() == ()
assert collect_tags("", " ") == ()
assert collect_tags(" пароли   ", "ЯВКИ", "") == ("явки", "пароли") or collect_tags(" пароли   ", "ЯВКИ", "") == ("пароли", "явки")
print("All clear")

print(arithmetic_mean([1, 2, 3]))
print(build_report("Том Йорк", [5, 4, 5]))
print(build_report("Том Йорк", [5, 4, 5], precision=1, prefix="РЕЗуЛЬТАТ"))
print(build_report(student="Том Йорк", results=[5, 4, 5], prefix="РЕЗУЛЬТАТ"))
print(collect_tags(" пароли   ", "ЯВКИ", "", lowercase=False) )

print("========== LEGB ==========")
course = 1

def outer():
    x = 2

    def inner():
        nonlocal x
        x += 1
    print("before inner:", x)
    inner()
    print("after inner:", x)
 
outer()
print("course не изменился:", course)

print("========== Wrong func ==========")
def add_result(value):
    results = []
    results.append(value)
    return results
print(add_result(5))
print(add_result(4))
print(add_result(3))

print("========== Practice task ==========")

def apply_to_results(operation, values):
    return [operation(v) for v in values]


def mult_on_2(value):
    return value * 2

values = [1, 2, 3, 4, 5]

print("Именная функция:", apply_to_results(mult_on_2, values))

print("Использование lambda:", apply_to_results(lambda x: x * 2, values))

def make_treshhold_checker(threshold):
    def checkup(x):
        return x >= threshold
    return checkup

check1 = make_treshhold_checker(2)
check2 = make_treshhold_checker(1000000000)

print(apply_to_results(check1, values))
print(apply_to_results(check2, values))
