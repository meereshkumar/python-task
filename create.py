class Course:
    def __init__(self, name):
        self.name = name

    def create_course(self):
        if self.name.strip():
            print("Course created successfully")
            print("Course Name:", self.name)
        else:
            print("Course name cannot be empty")


class Instructor:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_details(self):
        print("Instructor Name:", self.name)
        print("Instructor Age:", self.age)


course = Course(input("Enter Course Name: "))
course.create_course()

instructor = Instructor("nani", 23)
instructor.display_details()