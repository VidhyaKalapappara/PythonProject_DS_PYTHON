#factorial of number
# def facto():
#     n1=int(input("enter n1:"))
#     i=1
#     fact=1
#     while i<=n1:
#         fact*=i
#         i+=1
#     print(fact)
# facto()
#
# def facto(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     print(fact)
# facto(5)

def facto(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact
print(facto(5))


