#find the sum of unique elements
l=[1,2,3,4,5,6,7,5,4,3,2,1,9]
l2=set(l)
print(sum(list(l2)))


l2=[]
for i in l:
    if i not in l2:
        l2.append(i)
print(sum(l2))
