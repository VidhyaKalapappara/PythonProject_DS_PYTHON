#position based power elements in list
l=[1,6,7,10,9,8]
# new_l=[]
# for i,v in enumerate(l):
#     new_l.append(v**(i+1))
# print(new_l)

# #by using variable and loop
# l2=[]
# j=1
# for i in l:
#     l2.append(i**j)
#     j+=1
# print(l2)

#by using index number
l2=[]
for i in range(len(l)):
    l2.append(l[i] ** i+1)
print(l2)
