# Strong Number
#    A number whose sum of factorials of digits equals the number.
#    Example: 145
#    1! + 4! + 5! = 1 + 24 + 120 = 145
#    So, 145 is a Strong number.
#    If not equal, print Not a Strong number.
num = int(input("Enter a number: "))
temp = num
sum_fact = 0

while temp > 0:
    digit = temp % 10
    fact = 1
    i = 1
    while i <= digit:
        fact *= i
        i += 1
    sum_fact += fact
    temp //= 10

if sum_fact == num:
    print(f"{num} is a Strong Number")
else:
    print(f"{num} is Not a Strong Number")
