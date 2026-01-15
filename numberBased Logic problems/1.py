#Armstrong number.......sum of cubes of it's digits=org digit
num=int(input("enter number:"))
temp=num
sum=0
while num>0:
    rem=num%10
    sum+=rem**3
    num//=10
if temp==sum:
    print(f"{temp} is an Armstrong num")
else:
    print("Not an Armstrong")
