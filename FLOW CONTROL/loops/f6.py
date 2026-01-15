#read the lower and upper val from the user and print all the even numbers from the given range
l=int(input("enter lower value:"))
u=int(input("enter upper value:"))
if l>u:
    print("invalid inputs recheck")
for i in range(l,u+1):
    if i%2==0:
        print(i)