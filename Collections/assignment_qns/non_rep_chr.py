# 5. Write a program to find the first non-repeating character in a string.
# Example: 'swiss' → Output: 'w'

inp=input("enter a string:")
for i in inp:
    if inp.count(i)==1:
        print(f"{i} is the first non repeating char")
        break