# Create a class *Car* with constructor values:
# * company
# * model
# * mileage
# Add a method to display all car details clearly.
class Car:
    def __init__(self,company,model,mileage):
        self.company=company
        self.model=model
        self.mileage=mileage
    def car_details(self):
        print(self.company,self.model,self.mileage)
c1=Car('Maruti_suzuki','Swift',25)
c1.car_details()
