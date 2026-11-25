students = {
    "Анна": [78, 91, 84, 88],
    "Борис": [60, 72, 68],
    "Дарья": [95, 93, 97, 90],
    "Илья": [55, 61],
    "Том": [],
    "Курт": [67, 52, 42]
}

def mean(values):
    if not values:
        return 0
    return sum(values) / len(values)

def minimum(values):
    if not values:
        return 0
    min = 1000000000000
    for x in values:
        if x < min:
            min = x
    return min

def maximum(values):
    if not values:
        return 0
    max = -1
    for x in values:
        if x > max:
            max = x
    return max

def classify(score):
    match score:
        case score if score < 60:
            return "Недостаточно"
        case score if score < 75:
            return "Удовлетворительно"
        case score if score < 90:
            return "Хорошо"
        case score if score < 101:
            return "Отлично"
        case _:
            return "Uncorrect score value"

def student_summary(name: str, results: list):
    return {
        "Имя": name,
        "Минимум": minimum(results),
        "Максимум": maximum(results),
        "Среднее значение": round(mean(results), 2),
        "Итоговая оценка": classify(mean(results))
    }

def group_summary(students: dict):
    stat_cl = {
        "Оценка <Недостаточно>": [],
        "Оценка <Удовлетворительно>": [],
        "Оценка <Хорошо>": [],
        "Оценка <Отлично>": [],
        "Средний балл по группе": 0
    }
    mean_group_data = []

    for name in list(students.keys()):
        all_data = student_summary(name, students[name])
        if all_data['Итоговая оценка'] == "Uncorrect score value":
            print(f"Для студента {name} неккоректно введены данные")
            return {}
        stat_cl[f"Оценка <{all_data['Итоговая оценка']}>"].append(name)
        mean_group_data.extend(students[name])

    mean_group = mean(mean_group_data)
    stat_cl["Средний балл по группе"] = round(mean_group, 2)

    return stat_cl

def find_top_students(students: dict):
    means = {}
    for name, score in students.items():
        means[name] = mean(score)
    rating = sorted(means.items(), key=lambda item: item[1], reverse=True)
    top = rating[0][1]
    tops = {name: x for name, x in rating if x == top}
    return rating, tops


def format_report(student_data: dict, group_data: dict):
    print("========== Индивидуальная статистика ==========")
    for key, value in student_data.items():
        print(f"{key} --> {value}")

    print("========== Общая статистика ==========")
    if not group_data:
        print("Ошибка: группа пустая.")
        return 0
    for key, value in group_summary(group_data).items():
        if not group_summary:
            return 0
        if key == "Средний балл по группе":
            print(f"{key} --> {value}")
            continue
        print(f"{key} -->", *value)

    rating, tops = find_top_students(group_data)
    print("\n")
    print("ЛУЧШИЙ СРЕДНИЙ РЕЗУЛЬТАТ")
    for key, value in tops.items():
        print(f"{key} --> {value}")
    print("\n")
    print("ОБЩИЙ РЕЙТИНГ")
    for name, score in rating:
        print(f"{name} --> {round(score, 2)}")
    return 1

print("========== Staring test ==========")

print("SCEN_1")
format_report(student_summary("Курт", [67, 52, 42]), students)
print("\n")

print("SCEN_2")
stud_data = student_summary("Терминатор", [])
grup_data = {"Терминатор": []}
format_report(stud_data, grup_data)
print("\n")

print("SCEN_3")
stud_data = student_summary("Терминатор1", [23, 23, 23])
group_data = {
    "Терминатор1": [23, 23, 23],
    "Терминатор2": [23, 23],
    "Терминатор3": [23]
}
format_report(stud_data, group_data)
print("\n")

print("SCEN_4")
stud_data = student_summary("", [])
group_data = {

}
format_report(stud_data, group_data)
print("\n")

print("SCEN_5")
stud_data = student_summary("Абалдуй", [])
group_data = {
    "Абаладуй": [],
    "Не_абалдуй": [100, 100, 100]
}
format_report(stud_data, group_data)
print("\n")

print("SCEN_6")
stud_data = student_summary("Ч1", [])
group_data = {
    "Ч1": [],
    "Ч2": [59],
    "Ч3": [69],
    "Ч4": [74],
    "Ч5": [75],
    "Ч6": [89],
    "Ч7": [90],
    "Ч8": [100]
}
format_report(stud_data, group_data)
