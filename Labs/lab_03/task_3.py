submissions = [
    ("anna", "lab_01", 5),
    ("boris", "lab_01", 4),
    ("anna", "lab_02", 5),
    ("daria", "lab_01", 3),
    ("boris", "lab_02", 5),
    ("anna", "lab_01", 4),
]

all_stud = set()
all_labs = set()
atmp_list = {f"{name}": [] for name in ["anna", "boris", "daria"]}
best_res = {}
atmp_cnt = {}
for data in submissions:
    all_stud.add(data[0])
    all_labs.add(data[1])
    atmp_list[data[0]].append((data[1], data[2]))
    key = (data[0], data[1])
    if key not in best_res or data[2] > best_res[key]:
        best_res[key] = data[2]
    atmp_cnt[key] = atmp_cnt.get(key, 0) + 1
    
lab_01_stud = {s[0] for s in submissions if s[1] == "lab_01"}
lab_02_stud = {s[0] for s in submissions if s[1] == "lab_02"}

both_labs_stud = lab_01_stud & lab_02_stud

print("Обе работы сдавали студенты:", *both_labs_stud)

submissions.append(("masyanya", "lab_99", 3))

all_stud.add("masyanya")
all_labs.add("lab_99")
atmp_list["masyanya"] = [("lab_99", 3)]
best_res[("masyanya", "lab_99")] = 3
atmp_cnt[("masyanya", "lab_99")] = 1

all_inputs = [  
   "student masyanya",
    "best anna lab_01",
    "attempts boris lab_02",
    "completed lab_01"
]

for input in all_inputs:
    all_com = input.split()
    match all_com[0]:
        case "student":
            if len(all_com) == 1:  
                print(f"Команда {input} Ошибка: отсутствует ключ <name>")
                continue
            name = all_com[1]
            print(f"Лабораторные студента {name}:")
            for lab, points in atmp_list.get(name, []):
                print(f"{lab}: {points}")
        case "best":
            match len(all_com):
                case 1:
                    
                    print(f" Команда {input} Ошибка: отсутствуют ключи <name>, <lab>")
                    continue
                case 2:
                    print(f"Команда {input} Ошибка: отсутствуют ключи <name>  или <lab>")
                    continue
            name = all_com[1]
            lab = all_com[2]
            print(f"Лучший результат {name} по {lab}: {best_res[(name, lab)]}")
        case "attempts":
            match len(all_com):
                case 1:
                    print(f" Команда {input} Ошибка: отсутствуют ключи <name>, <lab>")
                    continue
                case 2:
                    print(f"Команда {input} Ошибка: отсутствует ключ <lab>")
                    continue
            name = all_com[1]
            lab = all_com[2]
            print(f"Количество попыток {name} по {lab}: {atmp_cnt[(name, lab)]}")
        case "completed":
            if len(all_com) == 1:
                print(f"Команда {input} Ошибка: отсутсвует ключ <lab>")
                continue
            lab = all_com[1]
            print(f"Завершили {lab}: ")
            print(*{stud_info[0] for stud_info in submissions if stud_info[1] == lab})
        case _:
            print(f"Ошибка: {input} неверная команда")