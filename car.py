class vehicle:
    def __init__(self, brand , model):
        self.brand = brand
        self.model = model
    def display_vehicle(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
class car(vehicle):
    def __init__(self, brand, model, fuel_type, seating_capacity):
        super().__init__(brand, model)
        self.fuel_type = fuel_type
        self.seating_capacity = seating_capacity
    def display_car(self):
        self.display_vehicle()
        print("Fuel Type:", self.fuel_type)
        print("Seating Capacity:", self.seating_capacity)
x=car("Toyota", "Camry", "Petrol", 5)
x.display_car()

