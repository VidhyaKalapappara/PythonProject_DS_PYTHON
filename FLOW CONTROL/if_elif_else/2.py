#find the largest among 2 numbers.print equal if both the numbers are same.
num1=int(input("enter the number:"))
num2=int(input("enter the number:"))
if num1>num2:
    print(f"{num1} is largest")
elif num2>num1:
    print(f"{num2} is largest")
else:
    print("numbers are equal")