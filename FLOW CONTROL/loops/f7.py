#fibonacci sequence
n=int(input("enter n:"))
a1=0
a2=1
print(a1)
print(a2)
for i in range(2,n):
    s=a1+a2
    print(s)
    a1=a2
    a2=s
