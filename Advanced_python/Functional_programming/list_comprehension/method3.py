#method3 if else
#range 1 to 50...even->square.....odd->cubes print
# l=[(i**2,'even') if i%2==0 else (i**3,'odd') for i in range(1,51)]
# print(l)

#range 1 to 50....1 to 15->small.....16 to 35 ->medium.....36-50->large
l=[(i,'small') if i in range(1,16) else (i,'medium') if i in range(16,36) else (i,'large') for i in range(1,51)]
print(l)