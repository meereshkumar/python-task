class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Doctor(Person):
    def __init__(self, name, age, department):
        super().__init__(name, age)
        self.department = department

    def display_doctor(self):
        self.display()
        print("Department:", self.department)


class Patient(Person):
    def __init__(self, name, age, disease):
        super().__init__(name, age)
        self.disease = disease

    def display_patient(self):
        self.display()
        print("Disease:", self.disease)


d = Doctor("Siddhu", 40, "Cardiology")
d.display_doctor()

p = Patient("Nani", 25, "Fever")
p.display_patient() 