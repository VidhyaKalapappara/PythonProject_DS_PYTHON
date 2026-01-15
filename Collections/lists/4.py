#create a squared list from the given list
l=[2,3,6,4,3]
# print(list(i*i for i in l))
sq_list=[]
for i in l:
    sq_list.append(i*i)
print(sq_list)
