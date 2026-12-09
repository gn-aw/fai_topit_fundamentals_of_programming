from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime
from collections import Counter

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

def is_s1(event):
    return event.sid == "s1"

by_func = FilteredJournalView(jrnl, is_s1)     
by_lambda = FilteredJournalView(jrnl, lambda e: e.sid == "s1")   

print(len(list(by_func)), len(list(by_lambda)))  
print(len(list(by_func)), len(list(by_func)))   