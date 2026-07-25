class Employee:
    def __init__(self):
        self.name = input("Enter employee name: ")
        self.dept = input("Enter department: ")
        self.salary = input("Enter salary: ")
    def display(self):
        print("Employee Details")
        print("Employee Name:", self.name)
        print("Department:", self.dept)
        print("Salary:", self.salary)
emplist = int(input("Enter number of employees: "))
for i in range(emplist):
    print("Enter details of Employee :", )
    e = Employee()
    e.display()
    