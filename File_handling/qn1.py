#customer1.txt file questions
#Dancer prof, fname, lname, age
f=open(r"C:\Users\vidhy\Downloads\customer1.txt")
# for i in f:
#     data=i.rstrip('\n').split(',')
#     if data[4]=='Dancer':
#         print(data[1:4])

#Age above 50 fname, lname, age, prof
# for i in f:
#     data=i.rstrip('\n').split(',')
#     if int(data[3])>50:
#         print(data[1:5])

#Age range 25 to 40 fname, lname, age, prof
# for i in f:
#     data=i.rstrip('\n').split(',')
#     age=int(data[3])
#     if 25<age<40:
#         print(data[1:5])

#india work, fname, lname, age, prof
# for i in f:
#     data=i.rstrip('\n').split(',')
#     if data[-1]=='india':
#         print(data[1:5])

#india work and age above 50 fname, lname, age
# for i in f:
#     data=i.rstrip('\n').split(',')
#     if data[-1]=='india' and int(data[3])>50:
#         print(data[1:4])

#india work and pro Dancer fname, lname, age
# for i in f:
#     data=i.rstrip('\n').split(',')
#     if data[-1]=='india' and data[4]=='Dancer':
#         print(data[1:4])

#Pilot prof fname, lname, age
# for i in f:
#     data=i.rstrip('\n').split(',')
#     if data[4]=='Pilot':
#         print(data[1:4])

#Pilot prof and age above 40 fname, lname, age
# for i in f:
#     data=i.rstrip('\n').split(',')
#     if data[4]=='Pilot' and int(data[3])>40:
#         print(data[1:4])

#us work fname, lname, age
# for i in f:
#     data=i.rstrip('\n').split(',')
#     if data[-1]=='us':
#         print(data[1:4])

#uk work and age above 50 fname, lname, age
# for i in f:
#     data=i.rstrip('\n').split(',')
#     if data[-1]=='uk' and int(data[3])>50:
#         print(data[1:4])

#Each profession count
# d={}
# for i in f:
#     data=i.rstrip('\n').split(',')
#     pro=data[4]
#     if pro in d:
#         d[pro]+=1
#     else:
#         d[pro]=1
# for i in d:
#     print(i,d[i])

#Each Location count
# d={}
# for i in f:
#     data=i.rstrip('\n').split(',')
#     loc=data[-1]
#     if loc in d:
#         d[loc]+=1
#     else:
#         d[loc]=1
# for i in d:
#     print(i,d[i])

#Each Age group count
d={}
for i in f:
    data=i.rstrip('\n').split(',')
    age=data[3]
    if age in d:
        d[age]+=1
    else:
        d[age]=1
for i in d:
    print(i,d[i])