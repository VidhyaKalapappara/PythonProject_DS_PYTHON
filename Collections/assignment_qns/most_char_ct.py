#Write a program to find the character that appears the most number of times in a string.
#Example: 'banana' → 'a' appears 3 times.
inp=input("enter the string:")
ct=0
char=''
for i in inp:
    if inp.count(i) >ct:
        ct=inp.count(i)
        char=i
print(f"{char} appears {ct} times")


