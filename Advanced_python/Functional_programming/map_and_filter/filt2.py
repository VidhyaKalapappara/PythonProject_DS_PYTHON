# From the list [5, 10, 15, 20, 25], keep only the numbers greater than *12* using filter and a lambda.
l=[5, 10, 15, 20, 25]
f= list(filter(lambda x:x>12,l))
print(f)