string="Python makes it easy to write powerful and readable code quickly"
#Count number of spaces in a string
l=len([i for i in string.split()])-1
print(l)

#Find total number of vowels in a string
p=len([i for i in string if i in 'aeiouAEIOU'])
print(p)

#Find all of the words in a string that are less than 4 letters
r=[i for i in string.split() if len(i)<4]
print(r)