#find largest among three numbers
num1=int(input("enter num1:"))
num2=int(input("enter num2:"))
num3=int(input("enter num3:"))
# if num1>num2:
#     if num1>num3:
#         print(f"{num1} is largest")
#     else:
#         print(f"{num3} is largest")
# else:
#     if num2>num3:
#         print(f"{num2} is largest")
#     else:
#         print(f"{num3} is largest")


# if num1 >= num2 and num1 >= num3:
#     print(f"{num1} is largest")
# elif num2 >= num3:
#     print(f"{num2} is largest")
# else:
#     print(f"{num3} is largest")

if num1 > num2 and num1 > num3:
    print(f"{num1} is the largest number")
elif num2 > num1 and num2 > num3:
    print(f"{num2} is the largest number")
elif num3 > num1 and num3 > num2:
    print(f"{num3} is the largest number")
elif num1 == num2 == num3:
    print(f"All are equal and the number is {num1}")
else:
    print("Two numbers are equal and larger than the third")
