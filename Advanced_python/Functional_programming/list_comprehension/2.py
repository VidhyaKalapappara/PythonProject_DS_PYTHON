#method 2
# #print even numbers in the range of 1 to 50
# l=[i for i in range(1,51) if i%2==0]
# print(l)
#
# #print 1 to 30 odd numbers
# l=[i for i in range(1,31) if i%2!=0]
# print(l)
#
# #range 1 to 30....multiples of 5
# l=[i for i in range(1,31) if i%5==0]
# print(l)
#
# #cube of odd numbers between 1 to 20
# l=[i**3 for i in range(1,21) if i%2!=0]
# print(l)

#sum of even numbers between 1 to 20
l=[i for i in range(1,21) if i%2==0]
print(sum(l))

#numbers divisible by 3 and 5 in between 1 and 20
l=[i for i in range(1,21) if i%3==0 and i%5==0]
print(l)