---
tags:
  - Лаба
  - ОП
  - Отчет
---
# Task_1

При добавлении 4ой строки с `next()` в файл, при запуске возникла ошибка:

```python
  File "c:\python code\Labs\lab_04\task_1.py", line 10, in <module>
    print(next(iterator))
          ~~~~^^^^^^^^^^
StopIteration
```

Реализация `consume`:

```python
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
```

Проверка обходов:

*Код*:

```python
l = [1, 2, 3]
it = iter(l)

print(list(l))
print(list(l))

print(list(it))
print(list(it))

```

*Вывод*:

```powershell
[1, 2, 3]
[1, 2, 3]
[1, 2, 3]
[]
```

>Это означает что список при каждом обходе создает новый итератор и его можно обходить бесконечно, но сам итератор одноразовый, и после исчерпания он останется пустым.

## Практическое расширение

Реализация `my_enumerate`:

```python
def my_enumerate(iterable, start=0):
    i = start
    for x in iterable:
        yield i, x
        i += 1
```

Реализация `my_zip`:

```python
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
```

## Вопросы для анализа
1. Возвращает сам итератор, для этого объекта.
2. После исчерпания данных `next()` приводит к ошибке `StopIteration`
3. Поскольку итератор для итератора - это и есть сам итератор.

# Task_2

*Реализация класса*:

```python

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

```

*Для теста*:

```python
rng = StepRange(0, 5, 1)
it1 = iter(rng)
it2 = iter(rng)
```

Получены данные:

| Шаг | Вызов       | Состояние it1 | Состояние it2 |
| --- | ----------- | ------------- | ------------- |
| 1   | `next(it1)` | 1             | 0             |
| 2   | `next(it2)` | 1             | 1             |
| 3   | `next(it1)` | 2             | 1             |
| 4   | `next(it2)` | 2             | 2             |
| 5   | `next(it1)` | 3             | 2             |
| 6   | `next(it2)` | 3             | 3             |
| 7   | `next(it1)` | 4             | 3             |
| 8   | `next(it2)` | 4             | 4             |
| 9   | `next(it1)` | 5             | 4             |
| 10  | `next(it2)` | 5             | 5             |

## Практическое расширение

*Добавленные функции*:

```python
   def __len__(self):
        return abs(self.start - self.stop) // abs(self.step) + 1

    def __contains__(self, value):
        if self.step > 0:
            cond = self.start <= value < self.stop
        else:
            cond = self.stop < value <= self.start
        return cond and (value - self.start) % self.step == 0
    
    def __repr__(self):
        return f"StepRange({self.start}, {self.stop}, {self.step})"
```

> `__contains__()` выполняет около 5 операций для одного диапазона, в то время как полный перебор значений, может кратно превышать данный метод по количеству операций.

## Вопросы для анализа

1. Чтобы при каждом новом обходе мог создаваться новый итератор.
2. Тогда объект станет одноразовым, все обходы после первого, будут начинаться и сразу заканчиваться.
3. Затраты по памяти - $O(1)$

# Task_3

Реализация функций:

```python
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

```

Проверка кода:

```python
raw_lines = ["10.0", "", "12.5", "100.0", "11.5", "13.0", "9.5"]
print(list(moving_average(filter_range(read_measurements(raw_lines), 12.5, 200.0), 3)))
```

*Ожидаемый вывод*:

```python
[41.8333...]
```

*Полученный вывод*:

```python
[41.833333333333336]
```

Следующая проверка:

```python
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
```

*Вывод*:

```python
== Дополнительная проверка ==
Первые два: 11.25 12.0
Остальные: [12.25, 11.25]
Новый обход: []
Генератор все
Новый: [11.25, 12.0, 12.25, 11.25]
Старый: []
```

>Можно сделать данные выводы:
>- `next()` забирает значения по одному и конвейер помнит позицию.
>- `list(pip1)` собирает только то что еще не выдано.
>- При повторном обходе получается пустой массив, так как генератор исчерпывается.
>- Новый конвейер дает новый генератор, поэтому получается совершить еще один обход.

Код для создания структур:

```python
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
```

*Вывод*:

```python
== Создание структур ==
Квадраты нечетных чисел: [4, 16, 36, 64, 100, 144, 196, 256, 324, 400]
Множество длинн строк: {2, 4, 5, 7, 10}
Словарь квадратов {1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64, 9: 81, 10: 100}
Сумма квадратов: 333333328333333350000000
```

> Разница между включением и генераторным выражением состоит в том, что списковое включение сразу вычисляет все элементы и выделяет под них память, что может сильно ударить по памяти для больших значений. Генератор же хранит только текущее состояние и работает одинаково быстро независимо от размера диапазона.

Реализация универсальных генераторов:

```python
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
```

Объединение с предыдущем конвейером:

```python
pip3 = make_pipeline()

batches = batch(drop(1, pip3), 2)
print("Пример конвейера:", list(batches))
```

*Вывод*:

```python
Пример конвейера: [[12.0, 12.25], [11.25]]
```

Код сравнения памяти:

```python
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
```

*Результат*:


```python
== Сравнение памяти ==
Конвейер: результат --> 50000 пик --> 9.4 КБ
Списки: результат --> 50000 пик --> 8467.0 КБ
```

# Task_4

Создание всех классов (включая альтернативный конструктор и статический метод):

```python
from dataclasses import dataclass

@dataclass
class Submission:
    sid: str
    lid: str
    atmp: int
    scr: float
    com: str = ""

    def __post_init__(self):
        if not self.lid or not self.sid:
            raise ValueError("lid or sid is None")
        if self.atmp <= 0:
            raise ValueError("atmp must be > 0")
        if not(0 <= self.scr <= 100):
            raise ValueError("scr not in [0, 100]")


class Student:
    def __init__(self, sid, name):
        self.sid = sid
        self.name = name
        self._submissions = []

    @staticmethod
    def is_val_id(sid):
        return isinstance(sid, str) and sid != ""

    @classmethod
    def from_full_name(cls, sid, fname):
        if not (cls.is_val_id(sid)):
            raise ValueError("Empty full_name")
        norm_name = " ".join(fname.split())
        return cls(sid, norm_name)

    def add_submission(self, lab: Submission):
        self._submissions.append(lab)

    @property
    def submissions(self):
        return list(self._submissions)

    @property
    def average_score(self):
        if not self._submissions:
            return 0.0
        return sum(lab.scr for lab in self._submissions) / len(self._submissions)

    def best_score(self, lid):
        return max(lab.score for lab in self._submissions if lab.lid == lid)

    def __len__(self):
        return len(self.submissions)

    def __iter__(self):
        return iter(self.submissions)

    def __str__(self):
        return(f"{self.name} ({self.sid}): всего попыток --> {len(self)}, средний балл --> {self.average_score():.1f}, лучший результат --> {self.best_score()}")

    def __repr__(self):
        return (f"Student(student_id={self.sid!r}, name={self.name!r}, "
                f"submissions={len(self.submissions)})")


class Course:
    def __init__(self):
        self._students: dict[str, Student] = {}

    def add_student(self, stud: Student):
        if stud not in self._students:
            self._students[stud.sid] = stud

    def get_student(self, sid: str):
        try:
            return self._students[sid]
        except KeyError:
            raise KeyError(f"{sid} не найден")

    def sumbit(self, subm: Submission):
        self.get_student(subm.sid).add_submission(subm)

    def top_students(self, limit: int = 3):
        return sorted(
            self._students.values(), key=lambda s: s.average_score, reverse=True
        )[:limit]

    def __contains__(self, sid):
        return sid in self._students
    
    def __len__(self):
        return len(self._students)
    
    def __iter__(self):
        return iter(self._students.values())
```

## Анализ архитектуры

*Диаграмма классов*:

```mermaid
graph LR
sub["Submission"]
std["Student"] 
course["Course"]
```

>Композиции:
>- `Course` содержит `Student`
>- `Studen` содержит `Submission`

>Наследование между `Student` и `Submission` привело бы к нарушению подстановки класса `Submissions` в `Students` (можно было бы просто подставить `Studend`, что не имело бы смысла).

*Инварианты класса*:

- Для `Submission`:
  1. `sid` и `lid` всегда непустые
  2. `atmp` > 0
  3. 0 <= `scr` <= 100

- Для `Student`:
  1. Идентификатор всегда корректен.
  2. внутренний список `_submissions` нельзя изменять снаружи.
  3. `average_score` корректно работает при пустом списке.

- Для `Course`:
  1. Идентификаторы студентов уникальны.


*Примеры работы `len()`, `iter()` и `in`*:

```python
print("== Тест ==")

course = Course()
course.add_student(Student("s1", "Рик"))
course.add_student(Student.from_full_name("s2", " Морти Смит "))

course.submit(Submission("s1", "lab1", 1, 60))
course.submit(Submission("s1", "lab1", 2, 90))
course.submit(Submission("s2", "lab1", 1, 75))

rick = course.get_student("s1")

print("= len() =")

print(len(course))
print(len(rick))

print("= iter() =")

for stud in course:
    print(stud)

for sub in rick:
    print(sub.atmp, sub.scr)

it = iter(rick)
print(next(it))

print("= in =")

print("s1" in course)
print("s40000" in course)
```

*Полученный вывод*:

```python
== Тест ==
= len() =
2
2
= iter() =
Рик (s1): всего попыток --> 2, средний балл --> 75.0
Морти Смит (s2): всего попыток --> 1, средний балл --> 75.0
1 60
2 90
Submission(sid='s1', lid='lab1', atmp=1, scr=60, com='')
= in =
True
False
```

# Task_5

Реализация `CourseEvent` и его наследников:

```python
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Submission:
    sid: str
    lid: str
    atmp: int
    scr: float
    com: str = ""

    def __post_init__(self):
        if not self.lid or not self.sid:
            raise ValueError("lid or sid is None")
        if self.atmp <= 0:
            raise ValueError("atmp must be > 0")
        if not(0 <= self.scr <= 100):
            raise ValueError("scr not in [0, 100]")

class CourseEvent(ABC):
    def __init__(self, created_at: datetime):
        self.created_at = created_at

    @property
    @abstractmethod
    def sid(self):
        pass

    @abstractmethod
    def describe(self):
        pass

class SubmissionEvent(CourseEvent):
    def __init__(self, sub: Submission, created_at):
        super().__init__(created_at)
        self._sub = sub

    @property
    def sid(self):
        return self._sub.sid

    @property
    def submission(self):
        return self._sub

    def describe(self):
        sb = self._sub
        return f"сдал --> {sb.lid}, попытка --> {sb.atmp}, балл --> {sb.scr}"
    

class AttendanceEvent(CourseEvent):
    def __init__(self, sid, lesson, pr, created_at):
        super().__init__(created_at)
        self._sid = sid
        self.lesson = lesson
        self.pr = pr

    @property
    def sid(self):
        return self._sid

    def describe(self):
        stat = "пришел" if self.pr else "не пришел"
        return f"{self.lesson}: {stat}"

    
class CommentEvent(CourseEvent):
    def __init__(self, sid, text, created_at):
        super().__init__(created_at)
        self._sid = sid
        self.text = text

    @property
    def sid(self):
        return self._sid

    def describe(self):
        return f"комментарий: «{self.text}»"


```

Реализация остальных классов и функций:

```python
class CourseJournal:
    def __init__(self):
        self.events = []

    def add(self, event):
        self.events.append(event)

    def __len__(self):
        return len(self.events)

    def __iter__(self):
        return iter(self.events)

    def __getitem__(self, index):
        return self.events[index]

    def events_for_stud(self, sid):
        for ev in self.events:
            if ev.sid == sid:
                yield ev

    def events_by_type(self, ev_type):
        for ev in self.events:
            if isinstance(ev, ev_type):
                yield ev

    def summary(self):
        scrs = [x.submission.scr for x in self.events_by_type(SubmissionEvent)]
        return {
            "total": len(self.events),
            "students": len({x.sid for x in self.events}),
            "by_type": dict(Counter(type(x).__name__ for x in self.events)),
            "average_score": sum(scrs) / len(scrs) if scrs else None
        }

    def __str__(self):
        return f"Журнал курса: событий --> {len(self)}, студентов --> {self.summary()['students']}"

    def __repr__(self):
        return f"CourseJournal(events={len(self.events)})"

def render_timeline(events):
    return "\n".join(
        f"[{e.created_at:%H:%M}] {e.sid}: {e.describe()}" for e in events
    )

class ScoreView:
    def __init__(self, journal: CourseJournal):
        self.jl = journal

    def __iter__(self):
        for x in self.jl.events_by_type(SubmissionEvent):
            yield x.submission.scr
```

Разбор демонстрационного сценария:

```python
print("== Демонстрационный сценарий ==")

def t(h, m):
    return datetime(2026, 8, 6, h, m)

studs = {
    "s1": "Джонни",
    "s2": "Ви",
    "s3": "Девид"
}

jrnl = CourseJournal()
jrnl.add(AttendanceEvent("s1", "Лекция 1", True, t(9, 0)))
jrnl.add(AttendanceEvent("s2", "Лекция 1", True, t(9, 1)))
jrnl.add(AttendanceEvent("s3", "Лекция 1", False, t(9, 2)))
jrnl.add(SubmissionEvent(Submission("s1", "lab1", 1, 55), t(10, 0)))
jrnl.add(CommentEvent("s1", "Исправьте вывод", t(10, 30)))
jrnl.add(SubmissionEvent(Submission("s1", "lab1", 2, 90), t(11, 0)))
jrnl.add(SubmissionEvent(Submission("s2", "lab1", 1, 75), t(11, 15)))
jrnl.add(CommentEvent("s2", "Хорошая работа", t(11, 30)))
jrnl.add(SubmissionEvent(Submission("s3", "lab1", 1, 40), t(12, 0)))
jrnl.add(AttendanceEvent("s3", "Лекция 2", True, t(13, 0)))

print(jrnl)
print(repr(jrnl))
print(len(jrnl))

print("= Для одного стуента =")
for x in jrnl.events_for_stud("s1"):
    print(x.describe())

print("= Для одного типа =")
for x in jrnl.events_by_type(SubmissionEvent):
    print(x.sid, x.describe())

print("= Срез журнала [3:6] =")
for x in jrnl[3:6]:
    print(x.describe())

print("= Шкала =")
print(render_timeline(jrnl))

print("= ScoreView =")
view = ScoreView(jrnl)
scores = list(view)
print(scores)
print("повторный обход:", list(view))
print("максимум:", max(view))                   
print("среднее:", sum(view) / len(scores))
print("сводка:", jrnl.summary())
```

*Полученный результат*:
```python
== Демонстрационный сценарий ==
Журнал курса: событий --> 10, студентов --> 3
CourseJournal(events=10)
10
= Для одного стуента =
Лекция 1: пришел
сдал --> lab1, попытка --> 1, балл --> 55
комментарий: «Исправьте вывод»
сдал --> lab1, попытка --> 2, балл --> 90
= Для одного типа =
s1 сдал --> lab1, попытка --> 1, балл --> 55
s1 сдал --> lab1, попытка --> 2, балл --> 90
s2 сдал --> lab1, попытка --> 1, балл --> 75
s3 сдал --> lab1, попытка --> 1, балл --> 40
= Срез журнала [3:6] =
сдал --> lab1, попытка --> 1, балл --> 55
комментарий: «Исправьте вывод»
сдал --> lab1, попытка --> 2, балл --> 90
= Шкала =
[09:00] s1: Лекция 1: пришел
[09:01] s2: Лекция 1: пришел
[09:02] s3: Лекция 1: не пришел
[10:00] s1: сдал --> lab1, попытка --> 1, балл --> 55
[10:30] s1: комментарий: «Исправьте вывод»
[11:00] s1: сдал --> lab1, попытка --> 2, балл --> 90
[11:15] s2: сдал --> lab1, попытка --> 1, балл --> 75
[11:30] s2: комментарий: «Хорошая работа»
[12:00] s3: сдал --> lab1, попытка --> 1, балл --> 40
[13:00] s3: Лекция 2: пришел
= ScoreView =
[55, 90, 75, 40]
повторный обход: [55, 90, 75, 40]
максимум: 90
среднее: 65.0
сводка: {'total': 10, 'students': 3, 'by_type': {'AttendanceEvent': 4, 'SubmissionEvent': 4, 'CommentEvent': 2}, 'average_score': 65.0}
```

Реализация `DeadlineEvent` и `FilteredJournalView` :

```python
class DeadlineEvent(CourseEvent):
    def __init__ (self, sid, lid, ddline, created_at):
        super().__init__(created_at)
        self.sid = sid
        self.lid = lid
        self.ddline = ddline

    def describe(self):
        return f"дедлайн по {self.lid}: {self.ddlinne:%d.%m %H:%M}"

class FilteredJournalView:
    def __init__(self, journal, predicate):
        self._journal = journal
        self._predicate = predicate

    def __iter__(self):
        for event in self._journal:
            if self._predicate(event):
                yield event
```

## Сравнение механизмов
**Наследование** - выражает отношение *является*. В решении наследование использовано в иерархии событий: `SubmissionEvent`, `AttendanceEvent`, `CommentEvent` и `DeadlineEvent`.

**Композиция** - выражает отношение *имеет*. Один объект хранит другой внутри себя. В решении можно найти композиции у: `SubmissionEvent` - использование `Submission`, `Student` - содержит список своих работ, `CourseJournal` - содержит список событий.

**Протоколы** - выражает отношение *умеет*. Набор методов, по которым язык понимает как обращаться с объектом, общий предок при этом не нужен. В решении встречаются методы:
`__len__`, `__iter__`, `__getitem__`.