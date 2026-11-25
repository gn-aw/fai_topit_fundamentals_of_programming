def result_maker(stud_data):
    res = stud_data[0]
    ex_type = stud_data[1]
    mis = stud_data[2]
    if res not in range(0, 101) or mis not in range(0, 6):
        print("Введены некорректные данные")
        exit
    match ex_type:
            case "exam":
                print("========== Экзаминационная работа ==========")
            case "project":
                print("========== Проектная работа ==========")   
            case "practice":
                print("========== Практическая работа ==========")  
            case _:
                print("Ошибка: неизвестный тип работы")
                return None
    levels = ["Отличный", "Хороший", "Удовлетворительный", "Недостаточный"]
    ind = 0
    match res:
        case x if x in range(90, 101):
            ind = 0
        case x if x in range(75, 90):
            ind = 1
        case x if x in range(60, 75):
            ind = 2
        case x if x in range(0, 60):
            ind = 3
    if mis > 3 and ind != 3:
        level = levels[ind + 1]
    else:
        level = levels[ind]
    print(f"Количество баллов: {res}")
    print(f"Занятий пропущено: {mis}")
    print(f"Итоговая оценка: {level}")
    return ind
import random
print("========== Тест сценариев ==========")
scen_num = 1
for points in [0, 59, 60, 74, 75, 89, 90, 100]:
    data = [points, random.choice(["exam", "practice", "project"]), random.randint(0, 3)]
    print(f"          Сценарий номер {scen_num}")
    void = result_maker(data)
    scen_num += 1
print(f"          Сценарий номер {scen_num}")
void = result_maker([100, "общественные работы", 5])
print("========== Конец теста ==========")

print("========== Практическое расширение ==========")
massive_data = [(random.randint(0, 100), random.choice(["exam", "practice", "project"]), random.randint(0, 4)) for i in range (10)]
stat = [0, 0, 0, 0]
for x, i in enumerate(massive_data):
    print(f"{x + 1})")
    res = result_maker(i)
    stat[res] += 1
print("========== Итоговая сводка ==========")
print(f"Oценок <<Отличный>> --> {stat[0]}")
print(f"Oценок <<Хороший>> --> {stat[1]}")
print(f"Oценок <<Удовлетворительный>> --> {stat[2]}")
print(f"Oценок <<Недостаточный>> --> {stat[3]}")

