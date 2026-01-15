# Create a class *Laptop* with constructor attributes:
# * brand
# * RAM
# * price
# Create *three* laptop objects and print the details of each laptop.
class Laptop:
    def __init__(self,brand,ram,price):
        self.brand=brand
        self.ram=ram
        self.price=price
    def details(self):
        print(self.brand,self.ram,self.price)
l1=Laptop('HP',512,50000)
l2=Laptop('Dell','256',40000)
l3=Laptop('azus',512,80000)
l1.details()
l2.details()
l3.details()
