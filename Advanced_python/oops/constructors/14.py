# Create a class *Item* with constructor inputs:
# * item name
# * quantity
# * price per unit
# Add a method to calculate:
# Total bill = quantity × price per unit
class Item:
    def __init__(self,name,qty,price):
        self.name=name
        self.qty=qty
        self.price=price
    def calculate(self):
        print(f"Total bill is :{self.qty * self.price}")
p=Item('apple',10,190)
p.calculate()