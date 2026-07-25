class Movie:
    def __init__(self,name,price,tickets):
        self.name=name
        self.price=price
        self.tickets=tickets
    def booking_tickets(self):
        print("Booking successfully")
     
    def calculate_bill(self):
        print("total bill   :",self.price * self.tickets)
    def display(self):
        print("Movie name   :",self.name)
        print("Ticket price :",self.price)
        print("No.of tickets:",self.tickets)
m=Movie("PUSHPA",150,3)
m.booking_tickets()
m.display()
m.calculate_bill()