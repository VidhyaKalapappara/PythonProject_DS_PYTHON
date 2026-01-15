l=[5,2,1,15,25,65,88,97,3,5,85,20,22]
#remove the multiple of 5
# for i in range(len(l)-1,-1,-1):
#      if l[i]%5==0:
#         l.remove(l[i])
# print(l)

# for i in range(len(l)-1,-1,-1):
#     if l[i] %5==0:
#         l.pop(i)
# print(l)

#try this with while loop
i=len(l)-1
while i>=0:
    if l[i]%5==0:
        l.pop(i)
    i-=1
print(l)
