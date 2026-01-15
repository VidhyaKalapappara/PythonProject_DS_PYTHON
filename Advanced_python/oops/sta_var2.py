# Task 2
# create a class  BankAccount with instance varibles
# acc_no , holder_name , balance
# add a static varible bank name
# create 2 account objects and print their details

class BankAccount:
    bank_name='SBI'
    def set_val(self,acc_no,holder_name,balance):
        self.acc_no=acc_no
        self.holder_name=holder_name
        self.balance=balance
    def print_val(self):
        print(self.acc_no,self.holder_name,self.balance,BankAccount.bank_name)
acc1=BankAccount()
acc1.set_val(5678,'vid',15000)
acc1.print_val()

acc2=BankAccount()
acc2.set_val(5999,'san',17000)
acc2.print_val()