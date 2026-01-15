# Create a class *Product* with constructor parameters:
# * name
# * price
# Add a method to apply *5% discount* and show the new price.
class Product:
    def __init__(self,name,price):
        self.name=name
        self.price=price
    def newprice(self):
        print(f'final price of {self.name} is :{self.price * .95}')
p=Product('Gold',100000)
p.newprice()
