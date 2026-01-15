# Create a class *Circle*.
# The constructor should take *radius* as input.
# Add a method to calculate the *area* using:
# Area = 3.14 × radius × radius

class Circle:
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        print(f"area of circle with radius {self.radius} is: {3.14 * self.radius * self.radius}")
c1=Circle(5)
c1.area()