# Write a python program that takes a sentence and returns a dictionary where:
# Keys are words in the sentence.
# Values are dictionaries with:
# “length”->Length of the word
# “is_palindrome”->True if the word is palindrome,otherwise False.
# “count” ->number of occurences of the word
#
# Sample Input:
# Sentence=”madam and racecar are level racecar madam”
#
# Sample Output:
# {“madam”:{‘length’:5,’is_palindrome”:True,’count’:2},
# “and”:{‘length’:3,’is_palindrome”:False,’count’:1},
# “racecar”:{‘length’:7,’is_palindrome”:True,’count’:2},
# “are”:{‘length’:3,’is_palindrome”:False,’count’:1},
# “level”:{‘length’:5,’is_palindrome”:True,’count’:1}
# }

# def fun_dict(s):
#     d={}
#     inp=s.split()
#     for i in inp:
#         d[i]={'length':len(i),'is_palindrome':i==i[::-1],'count':inp.count(i)}
#     return d
# s="madam and racecar are level racecar madam"
# op=fun_dict((s))
# print(op)

def fun_dict(s):
    d = {}
    inp = s.split()

    for word in inp:
        if word not in d:
            d[word] = {
                'length': len(word),
                'is_palindrome': word == word[::-1],
                'count': 1
            }
        else:
            d[word]['count'] += 1

    return d
#Sample Input
sentence = "madam and racecar are level racecar madam"

# Function Call
output = fun_dict(sentence)

# Print Output
print(output)