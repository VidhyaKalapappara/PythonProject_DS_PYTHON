#create cube of odd numbers from a  list
l=[1,2,3,4,5,6,7,8,9,10]
f=list(map(lambda x:x**3,list(filter(lambda a:a%2!=0,l))))
print(f)

