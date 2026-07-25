class student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def check_result(self):
        if self.marks > 50:
            return "pass"
        else:
            return "fail"


students = []

for i in range(3):
    name = input(f"Enter student {i + 1} name: ")
    marks = int(input(f"Enter marks for {name}: "))
    students.append(student(name, marks))

for student1 in students:
    print(student1.name, "got", student1.check_result())