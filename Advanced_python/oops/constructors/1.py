# Create a class *Rectangle*.
# The constructor should accept:
# * length
# * breadth
# Add a method to calculate and return the area of the rectangle.
class Rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def calc(self):
        return self.length * self.breadth
r1=Rectangle(9,8)
a=r1.calc()
print(f"area is : {a}")
