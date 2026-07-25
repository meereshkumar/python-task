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
        self.cart = []

    def add_item(self, foodname, qty):
        foodname = foodname.lower()
        if foodname in self.items and qty > 0:
            self.cart.append((foodname, qty, self.items[foodname] * qty))
            print("Item added to cart")
            return True
        else:
            print("Food item is not available or quantity is invalid")
            return False

    def place_order(self):
        if self.cart:
            self.total = sum(price for _, _, price in self.cart)
            print("Order Placed Successfully")
            return True
        else:
            print("No items in cart")
            return False


class FoodDelivery(UserLogin, FoodOrder):
    def __init__(self):
        UserLogin.__init__(self)
        FoodOrder.__init__(self)

    def generate_bill(self):
        print("BILL")
        for foodname, qty, price in self.cart:
            print("Food Name :", foodname)
            print("Quantity  :", qty)
            print("Amount    :", price)
        print("Total Amt :", self.total)


obj = FoodDelivery()

uname = input("Enter Username: ")
pwd = input("Enter Password: ")

if obj.login(uname, pwd):
    count = int(input("How many items do you want to order? "))

    for i in range(count):
        food = input(f"Enter Food Name {i + 1}: ").lower()
        qty = int(input(f"Enter Quantity for {food}: "))
        obj.add_item(food, qty)

    if obj.place_order():
        obj.generate_bill()