# Harshad (Niven) Number
#    A number that is divisible by the sum of its digits.
#    Example: 18
#    (1 + 8) = 9
#    18 ÷ 9 = 2 (no remainder)
#    So, 18 is a Harshad number.
#    If not divisible, print Not a Harshad number.

num=int(input("enter number:"))
temp=num
sum=0
while num>0:
    rem=num%10
    sum+=rem
    num//=10
if temp%sum==0:
    print(f"{temp} is a Harshad number")
else:
    print("Not a Harshad number")
    