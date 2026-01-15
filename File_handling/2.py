#read file from device
f=open(r"C:\Users\vidhy\Downloads\sample.txt")
for i in f:
    data=i.rstrip('\n').split()
    age=data[3]
    if age>'25':
        print(data[1:4])
