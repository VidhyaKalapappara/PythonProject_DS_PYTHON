# Create a class *Temperature* whose constructor receives a value in *Celsius*.
# Add a method to convert it into *Fahrenheit* using:
#
# F = (C × 9/5) + 32

class Temperature:
    def __init__(self,temp):
        self.temp=temp
    def fahrenheit(self):
        print("fahrenheit value is:")
        print((self.temp * 9/5)+32)
t1=Temperature(32)
t1.fahrenheit()
