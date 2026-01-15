# .Write a program that asks the user for their age and citizenship status (yes or no). If the user is 18 or older, check if they are a citizen.
#   If both conditions are true, print "Eligible to vote", otherwise print "Not eligible".
age=int(input("enter your age:"))
citizenship= input("enter yes if you are citizen otherwise no:")
if age>=18 and citizenship=="yes":
    print("Eligible to vote")
else:
    print("Not eligibile")

