# Most Frequent Word in a Sentence   # split()
# 7. Write a program to find the word that occurs the most in a sentence.
# Example: "this is a test and the test" → 'test' appear twice.

sent=input("enter any sentence:").split()
ct=0
wrd=''
for i in sent:
    if sent.count(i)>ct:
        ct=sent.count(i)
        wrd=i
print(f"{wrd} appears {ct} times")

