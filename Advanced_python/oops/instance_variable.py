class Person:
    def set_value(self,fname,lname,age):
        self.lname=lname
        self.fname=fname
        self.age=age
    def print_values(self):
        print(self.fname)
        print(self.lname)
        print(self.age)
person1=Person()
person1.set_value('vidhya','k',21)
person1.print_values()
