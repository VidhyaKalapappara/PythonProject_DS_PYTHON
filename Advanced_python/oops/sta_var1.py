# Task1
# create a class  name Employee
# details -- id , fname , lname , age , prof , loc, company_name  (same company)
# 5 objects

class Employee:
    com_name='Luminar'
    def set_val(self,id,fname,lname,age,prof,loc):
        self.id=id
        self.fname=fname
        self.lname=lname
        self.age=age
        self.prof=prof
        self.loc=loc
    def prin_val(self):
        print(self.id,self.fname,self.lname,self.age,self.loc,Employee.com_name)
e1=Employee()
e1.set_val(1,'vid','k',22,'python','cpy')
e1.prin_val()

e2=Employee()
e2.set_val(2,'v','p',21,'l','h')
e2.prin_val()

e3=Employee()
e3.set_val(3,'sa','s',23,'j','l')
e3.prin_val()

e4=Employee()
e4.set_val(2,'v','p',21,'l','h')
e4.prin_val()

e5=Employee()
e5.set_val(1,'vid','k',22,'python','cpy')
e5.prin_val()