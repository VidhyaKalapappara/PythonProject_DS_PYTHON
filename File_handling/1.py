#read from same package do just mention the filename otrherwise copy the path

# f=open('details','r')
# for i in f:
#     print(i)

#read from different package file method1

# f=open('C:/Users/vidhy/PycharmProjects/PythonProject_DSC/demo_file/course_details','r')
# for i in f:
#     print(i)
#in the above code we changed \ into / in the absolute path of file


#method 2
f=open(r'C:\Users\vidhy\PycharmProjects\PythonProject_DSC\demo_file\course_details')
for i in f:
    print(i)
