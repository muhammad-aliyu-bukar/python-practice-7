class Student:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades
   
    def average(self):
        return sum(self.grades) / len(self.grades) if self.grades else 0.0
class Classroom:
    def __init__(self):
        self.students = []
   
    def add_student(self, student):
        self.students.append(student)
   
    def class_average(self):
        if not self.students:
            return 0.0
        total_average = 0
        for student in self.students:
            total_average += student.average()
        return total_average / len(self.students)
classroom = Classroom()
classroom.add_student(Student("Alice", [80, 90, 100]))
classroom.add_student(Student("Bob", [70, 80, 90]))
classroom.add_student(Student("Charlie", [90, 95, 100]))
print(classroom.class_average())