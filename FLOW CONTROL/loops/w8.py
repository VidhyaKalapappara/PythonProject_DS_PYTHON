#GCD of 2 numbers
# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))
#
# a = num1
# b = num2
#
# while b != 0:
#     a, b = b, a % b   # Euclidean algorithm
#
# print(f"GCD of {num1} and {num2} is: {a}")

n1=int(input("enter n1:"))
n2=int(input("enter n2:"))
if n1>n2:
    num=n2
else:
    num=n1
i=1
gcd=0
while num>=i:
    if n1%i==0 and n2%i==0:
            gcd=i
    i+=1
print(f"gcd is {gcd}")



