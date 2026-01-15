#check a number is even or odd
# def even_odd():
#     n=int(input("enter number:"))
#     if n%2==0:
#         print("even")
#     else:
#         print("Odd")
# even_odd()

# def even_odd(a):
#     if a%2==0:
#         print("even")
#     else:
#         print("odd")
# even_odd(109)

def even_odd(a):
    if a%2==0:
        return "even"
    else:
        return "odd"
print(even_odd(109))