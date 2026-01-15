#sum of digits using while loop
num=int(input("enter number:"))
sum=0
while num>0:
    temp=num%10
    sum+=temp
    num=num//10
print(sum)
