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
        if not Student.is_val_id(sid):
            raise ValueError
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
        return max(lab.scr for lab in self._submissions if lab.lid == lid)

    def __len__(self):
        return len(self.submissions)

    def __iter__(self):
        return iter(self.submissions)

    def __str__(self):
        return(f"{self.name} ({self.sid}): всего попыток --> {len(self)}, средний балл --> {self.average_score:.1f}")

    def __repr__(self):
        return (f"Student(student_id={self.sid!r}, name={self.name!r}, "
                f"submissions={len(self.submissions)})")


class Course:
    def __init__(self):
        self._students: dict[str, Student] = {}

    def add_student(self, stud: Student):
        if not stud.sid in self._students:
            self._students[stud.sid] = stud

    def get_student(self, sid: str):
        try:
            return self._students[sid]
        except KeyError:
            raise KeyError(f"{sid} не найден")

    def submit(self, subm: Submission):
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
