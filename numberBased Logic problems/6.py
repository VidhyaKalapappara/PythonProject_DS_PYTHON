# Disarium Number
#    The sum of digits raised to the power of their position equals the number.
#    Example: 135
#    1¹ + 3² + 5³ = 1 + 9 + 125 = 135
#    So, 135 is a Disarium number.
#    If not equal, print Not a Disarium number.
num=int(input("Enter number:"))
temp=num
l=len(str(num))
sod=0
while num>0:
    rem=num%10
    res=rem**l
    l-=1
    sod+=res
    num//=10
if temp==sod:
    print(f"{temp} is a Disarium number")
else:
    print("Not a Disarium number")
