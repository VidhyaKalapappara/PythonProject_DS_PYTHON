#print all the digits of a given number
num=int(input("enter number:"))
while num>0:
    remainder=num%10
    print(remainder)
    num=num// 10


