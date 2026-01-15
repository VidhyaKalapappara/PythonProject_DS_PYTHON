# Create a class *Student* with a constructor that takes:
# * student name
# * age
# Create an object and print the name and age using the object.

class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        print(self.name,self.age)

    def print_val(self):
        print(self.name)
obj=Student('vidhya',21)
#whwn the object is created the constructor is automatically called

obj.print_val()

