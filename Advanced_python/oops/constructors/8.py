# Create a class *StudentMarks* whose constructor accepts:
# * mark1
# * mark2
# * mark3
# Add a method to calculate the percentage using:
# Percentage = (total / 300) × 100
class StudentMarks:
    def __init__(self,mark1,mark2,mark3):
        self.mark1=mark1
        self.mark2=mark2
        self.mark3=mark3
    def percentage(self):
        total=self.mark1+self.mark2+self.mark3
        print(f"mark percentage is: {(total/300)*100}")
std=StudentMarks(87,90,99)
std.percentage()
