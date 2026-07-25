class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


class doctor(person):
    def __init__(self, name, age, department):
        super().__init__(name, age)
        self.department = department

    def display_doctor(self):
        self.display()
        print("Department:", self.department)


class patient(person):
    def __init__(self, name, age, disease):         
        super().__init__(name, age)
        self.disease = disease

    def display_patient(self):
        self.display()
        print("Disease:", self.disease)


class medicalintern(person):
    def __init__(self, id, name, age):
        super().__init__(name, age)
        self.id = id


x = medicalintern("E0001", "nani", 30)
x.display()

y = doctor("siddhu", 40, "Cardiology")
y.display_doctor()

p = patient("Ravi", 30, "fever")
p.display_patient()