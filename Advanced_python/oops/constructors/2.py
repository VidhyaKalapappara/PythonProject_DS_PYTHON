# Create a class *BankAccount* whose constructor accepts:
# * account number
# * account holder name
# * balance
# Add a method to display all the account details neatly.

class BankAccount:
    def __init__(self,acc_no,holder_name,balance):
        self.acc_no=acc_no
        self.holder_name=holder_name
        self.balance=balance
    def details(self):
        print(self.acc_no,self.holder_name,self.balance)
p=BankAccount(98765,'vidhya',500)
p.details()