# Spy Number
#    A number where the sum of digits equals the product of digits.
#    Example: 1124
#    Sum = 1 + 1 + 2 + 4 = 8
#    Product = 1 × 1 × 2 × 4 = 8
#    So, 1124 is a Spy number.
#    If not equal, print Not a Spy number.
#
num=int(input("Enter num:"))
s = 0
pro = 1
temp=num
while num>0:
    rem = num%10
    s += rem
    pro *= rem
    num//=10
if s==pro:
    print(f"{temp} is a Spy number")
else:
    print("Not an spy number")



