class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)


student = Student("Мадс Микккельсен", 60)
student.add_grade(5)
student.add_grade(4)

print(f"Студент: {student.name}")
print(f"Средний балл: {student.average()}")
