class employee:
    def __init__(self, emp_name, emp_id, basic_salary):
        self.emp_name = emp_name
        self.emp_id = emp_id
        self.basic_salary = basic_salary
    def display(self):
        print("employee Name :", self.emp_name)
        print("employee ID   :", self.emp_id)
        print("basic Salary  :", self.basic_salary)
    def bonus(self):
        if self.basic_salary >= 50000:
            bonus = self.basic_salary * 0.10
        else:
            bonus = self.basic_salary * 0.05
        print("bonus amount :", bonus)
name = input("enter employee Name: ")
emp_id = input("enter employee ID: ")
salary = float(input("enter Basic Salary: "))
emp = employee(name, emp_id, salary)
print("Employee details")
emp.display()
print("Bonus details")
emp.bonus()
