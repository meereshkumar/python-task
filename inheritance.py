class Animal:
    def eating(self):
        print("Animal is eating")
class cat(Animal):
    def sleeping(self):
        print("Cat is sleeping")

x = cat()
x.eating()
x.sleeping()