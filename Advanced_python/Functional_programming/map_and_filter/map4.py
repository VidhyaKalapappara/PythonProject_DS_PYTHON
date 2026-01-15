# Find the length of each word in ["apple", "kiwi", "banana"] using map and a lambda
l=["apple", "kiwi", "banana"]
f=list(map(lambda x:len(x),l))
print(f)