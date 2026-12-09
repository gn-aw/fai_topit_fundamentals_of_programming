values = [10, 20, 30]
iterator = iter(values)

print(iterator is values)
print(iter(iterator) is iterator)
print(next(iterator))
print(next(iterator))
print(next(iterator))

#print(next(iterator))

def consume(iterable) -> list:
    it = iter(iterable)
    res = []
    while True:
        try:
            x = next(it)
        except StopIteration:
            break    
        res.append(x)
    return res

print("== Проверка ==")

assert consume([1, 2, 3]) == [1, 2, 3], "Ошибка при list"
assert consume((1, 2, 3)) == [1, 2, 3], "ОШбика при tuple"
assert consume("abcdef") == ['a', 'b', 'c', 'd', 'e', 'f'], "Ошибка при string"
assert consume(range(0, 3)) == [0, 1, 2], "Ошибка при range"

used_it = iter([0, 1, 2, 3])
next(used_it)
next(used_it)

assert consume(used_it) == [2, 3], "Ошибка при использованном итераторе"

print("Успешно")

l = [1, 2, 3]
it = iter(l)

print(list(l))
print(list(l))

print(list(it))
print(list(it))

def my_enumerate(iterable, start=0):
    i = start
    for x in iterable:
        yield i, x
        i += 1

def my_zip(first, second):
    it_fr = iter(first)
    it_sec = iter(second)
    while True:
        try:
            a = next(it_fr)
            b = next(it_sec)
        except StopIteration:
            return
        yield a, b

def check_enum(iterable):
    print(f"= Проверка для {iterable} =")
    for i, x in my_enumerate(iterable):
        a, b = i, x
    print(f"{iterable} - Успешно")
    return 1

def check_zip(first, second):
    print(f"= Проверка для {first}, {second} =")
    for x, y in my_zip(first, second):
        a, b = x, y
    print(f"{first}, {second} - успешно")
    return 1


class StepRangeIterator:
    def __init__(self, start, stop, step):
        self.start = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        return self
    
    def __next__(self):
        if self.step < 0:
            if self.start <= self.stop:
                raise StopIteration
            
        if self.step > 0:
            if self.start >= self.stop:
                raise StopIteration

        num = self.start
        self.start += self.step
        return num
            
class StepRange:
    def __init__(self, start, stop, step):
        if step == 0:
            raise ValueError("Error: null step")
        
        self.start = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        return StepRangeIterator(self.start, self.stop, self.step)


print("== Проверка my_enumerate ==")

check_enum([1, 2, 3])
check_enum("ABC")
check_enum(range(0, 3))
check_enum(StepRange(0, 3, 1))

print("== Проверка my_zip ==")

check_zip([1, 2, 3], [4, 5, 6])
check_zip("ABC", "EFG")
check_zip(range(0, 3), range(4, 7))
check_zip(StepRange(0, 3, 1), StepRange(4, 7, 1))