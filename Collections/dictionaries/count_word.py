# sen=input("enter any sentence:").split()
# dic={}
# for i in sen:
#     dic[i]=sen.count(i)
# print(dic)

sen='cat rat hat cut cat'
l=sen.split()
dic={}
for i in l:
    if i not in dic:
        dic[i]=1
    else:
        dic[i]+=1
print(dic)
