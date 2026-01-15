salary=int(input("enter the salary:"))
yoe=int(input("enter the experience yrs:"))
bonus=salary*5/100
if yoe<6:
    print("no bonus")
else:
    print(f"bonus is {bonus}")