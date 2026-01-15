#create a list of 7 employees
#id,fir_name.lastname, age ,prof ,salary
emp_list=[[100,'vid','k',25,'developer',8000],
          [101,'jay','s',24,'ds',5000],
          [102,'gou','m',23,'java',2000],
          [103,'aby','k',23,'d',4000],
          [104,'aan','r',26,'py',7000],
          [105,'geet','l',23,'d',3000],
          [106,'jiya','p',26,'d',5000]]
#age>25 details
# for i in emp_list:
#     if i[3]>25:
#         print(i)

# for i in emp_list:
#     if i[3]==25:
#         print(i[1:5])

#print age and salary of python profesiionals
# for i in emp_list:
#     if i[4]=='py':
#         print(i[1::2])
#
# #age above 23 prof python fname lname age
# for i in emp_list:
#     if i[3]>23 and i[4]=='python':
#         print(i[1:4])

#find total salary of employees
su=0
for i in emp_list:
    su+=i[5]
print(su)