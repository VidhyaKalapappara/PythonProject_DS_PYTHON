#crete dic of 3 stdns with their mark
dic={'arun':90,'akash':50,'alok':70}
dic['sanjay']=100
dic['arun']=80
l=[]
#print key value downwards
for i in dic:
    print(i,dic[i])
dic.popitem()
print(dic)