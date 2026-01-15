# Find all of the numbers from 1–300 that have 3 in them---- [3,13,23,30,31,---
l=[i for i in range(1,301) if '3' in str(i)]
print(l)

#list=['apple', 'orange', 'grapes']   convert the list ===> Output: ['APPLE', 'ORANGE', 'GRAPES']

l=['apple', 'orange', 'grapes']
p=[i.upper() for i in l]
print(p)