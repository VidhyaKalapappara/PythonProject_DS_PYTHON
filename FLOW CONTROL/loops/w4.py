#find the sum of n natural numbers
# n=int(input("enter the input:"))
# s=0
# i=1
# while i<=n:
#     s+=i
#     i+=1
# print(f"sum of {n} natural number is {s}")

#sum of even numbers using while loop
# n=int(input("enter num:"))
# sum=0
# i=1
# while i<=n:
#     if i%2==0:
#         sum+=i
#     i+=1
# print(sum)

#sum of even numbers and odd numbers
n=int(input("enter number:"))
odd=0
even=0
i=1
while i<=n:
    if i%2==0:
        even+=i
    else:
        odd+=i
    i+=1
print(f"even sum is {even} and odd sum is {odd}")
