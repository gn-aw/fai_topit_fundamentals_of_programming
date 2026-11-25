def lin_find(A, x):
    ind = -1
    cnt = 0
    for i, y in enumerate(A):
        cnt += 1
        if x == y:
            ind = i + 1
            break
    return ind, cnt
measurements = [12, 15, 11, 18, 18, 9, 21, 15, 7, 18]
min_el = 1000000
max_el = 0
cnt_2 = 0
cnt_mid = 0
sum = 0
num = int(input())
for x in measurements:
    sum += x
    if x < min_el:
        min_el = x
    if x > max_el:
        max_el = x
    if x % 2 == 0:
        cnt_2 += 1
for x in measurements:
    if x > sum // len(measurements):
        cnt_mid += 1
print(f"Сумма: {sum}")
print(f"min: {min_el}")
print(f"max: {max_el}")
print(f"Количество четных эл.: {cnt_2}")
print(f"Количество эл., больше ср. арефм.: {cnt_mid}")
found_ind, void = lin_find(measurements, num)
print(f"Индес искомого элемента: {found_ind}")

print("========== Дополнительный эксперимент ==========")
import random, time
def num_is_pr(x):
    i = 2
    ans = 1
    while i * i <= x:
        if x % i == 0:
            ans = 0
            break
        i += 1
    return ans

def sel_sort(A):
    n = len(A)
    for i in range(n - 1):
        min_ind = i
        for j in range(i + 1, n):
            if A[j] < A[min_ind]:
                min_ind = j
        A[i], A[min_ind] = A[min_ind], A[i]
    return A


def bin_f(A, x):
    lf = 0
    rt = len(A) - 1
    cnt = 0
    while lf <= rt:
        md = (lf + rt) // 2
        md_el = A[(lf + rt) // 2]
        if md_el == x:
            cnt += 1
            return md, cnt
        if md_el > x:
            cnt += 2
            rt = md - 1
            continue
        if md_el < x:
            cnt += 3
            lf = md + 1
            continue
    return -1, cnt

time_lin = []
time_bin = []
for i in [10, 100, 1000]:
    test_arr = sorted([random.randint(0, 10**4) for i in range(i)])
    test_el = random.choice(test_arr)

    start = time.perf_counter()
    void, cnt = lin_find(test_arr, test_el)
    end = time.perf_counter()
    time_lin.append(f"Число проверок: {cnt} | Время {round((end - start) * 1e6, 2)} мкс")

    start = time.perf_counter()
    void, cnt = bin_f(test_arr, test_el)
    end = time.perf_counter()
    time_bin.append(f"Число проверок: {cnt} | Время {round((end - start) * 1e6, 2)} мкс")

res=[["Линейный поиск"] + time_lin,["Бинарный поиск"] + time_bin]
headers = ["", "10 элементов", "100 элементов", "1000 элементов"]
from tabulate import tabulate
print(tabulate(res, headers = headers, tablefmt = "grid"))