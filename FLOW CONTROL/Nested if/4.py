#Check triangle
a1=int(input("1st angle:"))
a2=int(input("2nd angle:"))
a3=int(input("3rd angle:"))
angle=a1+a2+a3
if angle==180:
    if a1==a2==a3:
        print("Equilateral triangle")
    elif a1==a2 or a2==a3 or a1==a3:
        print("Isosceles triangle")
    else:
        print("Scalene triangle")
else:
    print("Not a Triangle")