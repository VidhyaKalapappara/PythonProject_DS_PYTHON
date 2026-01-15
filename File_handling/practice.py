#create a file using python pgm. to read the file
#add the elements into a list and find sum also print the list
# f=open('numbers_file','r')
# l=[]
# for i in f:
#     l.append(int(i))
# print(l)
# print(sum(l))

#string methods in elements
f=open('numbers_file','r')
l=[]
for i in f:
    l.append(int(i.rstrip('\n')))
print(l)
print(sum((l)))
