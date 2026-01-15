#find vowels in a word
# word=input("enter any word:")
# for i in word:
#     if i in "aeiouAEIOU":
#         print(i)

# using functions frist method
# def vowels():
#     word=input("Enter any word:")
#     for i in word:
#         if i in "aeiouAEIOU":
#             print(i)
# vowels()

#method 3:with argument & return type
def vowels(word):
    result=""
    for i in word:
        if i in "aeiouAEIOU":
            result+=i
    return result
v=vowels("hello")
for i in v:
    print(i)


