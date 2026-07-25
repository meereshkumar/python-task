class customer:
    def __init__(self, customer_name, mobile_number):
        self.customer_name = customer_name
        self.mobile_number = mobile_number

class store(customer):
    def __init__(self, product_name, qty, price):
        self.product_name = product_name
        self.qty = qty
        self.price = price
    def display_total(self):
        total = self.qty * self.price
        print(f"Total: {total}")
class payment:
    def __init__(self, total):
        self.total = total
    def process_payment(self):
        if self.total > 0:
            print("payment successful")
        else:
            print("invalid order")
x=store("Laptop", 2, 50000)
x.display_total()
y=payment(x.qty * x.price)
y.process_payment()