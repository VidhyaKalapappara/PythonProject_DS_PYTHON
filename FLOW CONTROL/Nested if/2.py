#calculate electricity bill
#100 units=0rs

unit=int(input("enter your used current unit:"))
if unit <=100:
    print("no charge")
elif unit<=200:
    bill= unit-100 *5
else:
    bill= 100*5 + (unit-200)*10


print(f"bill is {bill}")