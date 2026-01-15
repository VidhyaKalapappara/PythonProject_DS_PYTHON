f=open(r'C:\Users\vidhy\PycharmProjects\PythonProject_DSC\demo_file\news_file')
# l=[]
d={}
for i in f:
    p=i.lower()
    l=p.split()
    for j in l:
        if j not in d:
            d[j]=l.count(j)
        else:
            d[j]+=1
print(d)

    #print(l)