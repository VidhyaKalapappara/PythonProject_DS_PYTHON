#create a class student .collect the details fof student id,name, age,location and college name
#crete 5 objects

#static variable is defined inside a class outside a method and also it is called using classname.variable_name
class Student:
    clg_name = 'LF'
    def set_val(self,ids=0,name='',age=0,loc=''):
        self.ids=ids
        self.name=name
        self.age=age
        self.loc=loc
    def print_val(self):
        print(self.ids,self.name,self.age,self.loc,Student.clg_name)
s1=Student()
s1.set_val(101,'vidhya',15,'cpy')
s1.print_val()

s2=Student()
s2.set_val(102,'sanjay',22,'koppam')
s2.print_val()

s3=Student()
s3.set_val(103,'anju',23,'cpy')
s3.print_val()

s4=Student()
s4.set_val(104,'gouri',23,'karalmanna')
s4.print_val()

