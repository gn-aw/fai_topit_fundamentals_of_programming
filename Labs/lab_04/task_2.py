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

print(list(StepRange(0, 5, 1)))
print(list(StepRange(5, 0, -1)))
print(list(StepRange(0, 0, 1)))
print(list(StepRange(0, 5, -1)))

rng = StepRange(0, 5, 1)
it1 = iter(rng)
it2 = iter(rng)

step = 1
for i in range(5):
    print(f"Шаг {step}| Вызов it1")
    next(it1)
    print(f"Состояние итераторов --> {it1.start} | {it2.start}")
    step += 1

    print(f"Шаг {step} | Вызов it2")
    next(it2)
    print(f"Состояние итераторов --> {it1.start} | {it2.start}")
    step += 1
