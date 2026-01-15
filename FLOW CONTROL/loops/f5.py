#factorial pf a number using for loop
n=int(input("enter num:"))
fact=1
if n==1:
    print(f"factorial is {fact}")
for i in range(1,n+1):
    fact*=i
print(fact)
