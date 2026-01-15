#program to reverse a number using while loop
num=int(input("enter number:"))
rev_num=0
while num>0:
    rem=num%10
    rev_num=rev_num*10+rem
    num//=10
print(rev_num)