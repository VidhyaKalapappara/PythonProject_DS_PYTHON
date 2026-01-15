#sum of integers using for loop
# n=int(input("enter n:"))
# sum=0
# for i in range(n+1):
#     sum+=i
# print(sum)

#sum of even and odd numbers using for loop below 100
even=0
odd=0
for i in range(100):
    if i%2==0:
        even+=i
    else:
        odd+=i
print(f"even sum is {even}  and odd sum is {odd}")