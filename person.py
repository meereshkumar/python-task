class person:
    def __init__(self, name, age, constructor):
        self.name = name
        self.age = age
        self.constructor = constructor
p= person("John", 30, "Engineer")
print(p.name)
print(p.age)
print(p.constructor)  

class student:
    def __init__(self, rollno, course):
        self.rollno = rollno
        self.course = course

s = student(1, "Computer Science")
print(s.rollno)
print(s.course)