class laptop:
    def __init__(self, brand, ram):
        self.brand = brand
        self.ram = ram


laptop1 = laptop("Dell", 16)
laptop2 = laptop("HP", 8)

print("Laptop 1:", laptop1.brand, laptop1.ram)
print("Laptop 2:", laptop2.brand, laptop2.ram)

