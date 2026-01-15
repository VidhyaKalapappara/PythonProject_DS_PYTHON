# Automorphic Number
#    A number whose square ends with the same number.
#    Example: 25
#    25² = 625 → ends with 25
#    So, 25 is an Automorphic number.
#    If not ending with same digits, print Not an Automorphic number.
num=int(input("enter number:"))
square=num*num
l=len(str(num))
a=10**l
if square % a ==num:
    print(f"{num} is an Automorphic")
else:
    print("not Automorphic")
