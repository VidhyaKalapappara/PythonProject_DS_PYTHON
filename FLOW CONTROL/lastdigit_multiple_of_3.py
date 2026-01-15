num=int(input("enter number:"))
last_digit=num%10
if last_digit % 3==0:
    print("last digit is multiple of 3")
else:
    print("last digit is not multiple of 3")
