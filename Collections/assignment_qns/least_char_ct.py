#2. Write a program to find the character that appears the least number of times (excluding spaces).
#Example: 'mississippi' → 'm' appears once.
inp=input("enter any string:")
ct=9999
ch=''
for i in inp:
    if i==' ':
        continue
    if inp.count(i)<ct:
        ct=inp.count(i)
        ch=i
print(f"{ch} appears {ct} times")