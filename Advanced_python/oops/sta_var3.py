# Task 3
# product GST calculation
# create a class product with instance varibale
# name , price
# add static variable gst=18
# write a method to calculate final price = price +(price * gst/100)

class GSTcalc:
    gst=18
    def set_val(self,name,price):
        self.name=name
        self.price=price
    def final_price(self):
        print(f"GST of product {self.name} is :{self.price + (self.price*GSTcalc.gst/100)}")
c1=GSTcalc()
c1.set_val('gold',1000000)
c1.final_price()

