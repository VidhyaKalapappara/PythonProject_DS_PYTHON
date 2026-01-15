#ask the user a number and check the number is present in the given list
l=[]
for i in range(100):
    l.append(i)
inp=int(input("enter num:"))
if inp in l:
    print("element found")
else:
    print("not found")


#