while True:
    print("****MENU****")
    print("1.ADDITION")
    print("2.SUBTRACTION")
    print("3.MULTIPLICATION")
    print("4.DIVISION")
    print("5.EXIT")

    choice=int(input("Enter choice between 1 to 5:"))

    if choice in range(1,5):
        print("ENTER TWO NUMBERS FOR OPERATION")
        n1=int(input("Enter first number:"))
        n2=int(input("Enter second number:"))

        if choice==1:
            print(f"result of summation is {n1+n2}")
        elif choice==2:
            print(f"result of subtraction is {n1-n2}")
        elif choice==3:
            print(f"result of multiplication is {n1*n2}")
        elif choice==4:
            if n2==0:
                print("division by zero is not possible")
            else:
                print(f"result of division is {n1/n2}")
    else:
        print("invalid choice")

    if choice==5:
        print("Exited!!!")
        break

