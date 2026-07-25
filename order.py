class UserLogin:
    def __init__(self):
        self.username = "nani"
        self.password = "5268"

    def login(self, uname, pwd):
        if uname == self.username and pwd == self.password:
            print("Login Successful")
            return True
        else:
            print("Invalid Username or Password")
            return False

class FoodOrder:
    def __init__(self):
        self.items = {"pizza": 150, "burger": 100, "pasta": 120, "sandwich": 80}

    def place_order(self, foodname, qty):
        if foodname in self.items:
            self.foodname = foodname
            self.qty = qty
            self.total = self.items[foodname] * qty
            print("Order Placed Successfully")
            return True
        else:
            print("Food item is not available")
            return False


class FoodDelivery(UserLogin, FoodOrder):
    def __init__(self):
        UserLogin.__init__(self)
        FoodOrder.__init__(self)

    def generate_bill(self):
        print("BILL")
        print("Food Name :", self.foodname)
        print("Quantity  :", self.qty)
        print("Total Amt :", self.total)


obj = FoodDelivery()

uname = input("Enter Username: ")
pwd = input("Enter Password: ")

if obj.login(uname, pwd):
    food = input("Enter Food Name: ").lower()
    qty = int(input("Enter Quantity: "))

    if obj.place_order(food, qty):
        obj.generate_bill()