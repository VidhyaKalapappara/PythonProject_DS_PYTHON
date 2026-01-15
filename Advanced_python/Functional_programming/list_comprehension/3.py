#vowel count in a word
# word='Hello'.lower()
# l=len([i for i in word if i in 'aeiou'])
# print(l)

#cosonants count
word='Hello'.lower()
l=len([i for i in word if i not in 'aeiou'])
print(l)