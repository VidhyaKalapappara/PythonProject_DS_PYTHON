#create a new list get by subtracting current list elements from sum of list
l=[15,3,10,6,9,7]
s=sum(l)
l2=[]
for i in l:
    l2.append(s-i)
print(l2)
