# Create a class *Bike* with constructor values:
# * brand
# * model
# * mileage
# Add a method to check:
# * If mileage > 40, print “Good mileage”
# * Otherwise, print “Average mileage”
class Bike:
    def __init__(self,brand,model,mileage):
        self.brand=brand
        self.model=model
        self.mileage=mileage
    def mileage_checker(self):
        if self.mileage > 40:
            print(f"{self.model} has Good  mileage")
        else:
            print(f"{self.model} has Average count")
b1=Bike('Hero','splender',80)
b2=Bike('Royal enfield','Himalayan',30)
b1.mileage_checker()
b2.mileage_checker()

