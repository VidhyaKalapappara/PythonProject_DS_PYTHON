#Check for Duplicate Characters
#4. Write a program to check whether a string has duplicate characters or not.
#Example: 'unique' → Output: Yes (since 'u' appears more than once)

inp=input("enter a string:")
if len(inp)!=len(set(inp)):
    print("not unique")
else:
    print('unique')