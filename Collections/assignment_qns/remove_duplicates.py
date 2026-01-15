# Remove Duplicate Characters
# 6. Write a program that removes all duplicate characters and returns the string with only the first occurrence kept.
# Example: 'programming' → 'progamin'
inp=input("enter a string:")
l=[]
for i in inp:
    if i in l:
        continue
    else:
        l.append(i)
#new_s=''.join(l)
print(''.join(l))
