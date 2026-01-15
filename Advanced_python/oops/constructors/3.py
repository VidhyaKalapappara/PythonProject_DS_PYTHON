# Create a class *Employee* with:
# * name
# * salary
# Initialize them using a constructor.
# Add a method to increase the salary by *10%* and show the new salary.
class Employees:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def new_salary(self):
        print(f"new salary is {self.salary * 1.1}")
e1=Employees('vidhya',100000)
e1.new_salary()