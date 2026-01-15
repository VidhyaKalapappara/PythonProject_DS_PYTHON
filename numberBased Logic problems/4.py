# Neon Number
#    A number where the sum of digits of its square equals the number itself.
#    Example: 9
#    9² = 81
#    8 + 1 = 9
#    So, 9 is a Neon number.
#    If not equal, print Not a Neon number.
#
num=int(input("enter number:"))
square=num**2
s=0
while square>0:
    rem=square%10
    s+=rem
    square//=10
if s==num:
    print(f"{num} is a Neon Number")
else:
    print("Not a Neon number")