class Student:
    def __init__(self, name, grades=None):
        self.name = name
        self.grades = list(grades) if grades is not None else []

    def average(self):
        """Return the average of grades as a float. Return 0.0 when no grades are present."""
        if not self.grades:
            return 0.0
        total = 0
        for g in self.grades:
            total += g
        return total / len(self.grades)


s = Student('Alice', [80, 90, 100])
print(s.average())