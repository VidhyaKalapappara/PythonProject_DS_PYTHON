#check if a number is palindrome while loop
num=int(input("enter number:"))
temp=num
rev=0
while num>0:
    rem=num%10
    rev=rev*10+rem
    num=num//10
if temp==rev:
    print(f"{temp} palindrome")
else:
    print(f"{temp} not a palindrome")