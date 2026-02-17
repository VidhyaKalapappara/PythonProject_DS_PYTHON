#find digital root
#A digital root is the single-digit value obtained by repeatedly summing the digits of a number until only one digit remains
#function to find digit sum
def digit_sum(n):
    temp=n
    sum_of_dig=0
    while temp>0:
        dig=temp%10
        sum_of_dig+=dig
        temp//=10
    return sum_of_dig

#digital root logic
num=int(input("Enter any number:"))
while num>9:
    num=digit_sum(num)
print(num)