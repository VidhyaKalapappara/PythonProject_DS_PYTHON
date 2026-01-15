inp=input("enter string:").lower()
if inp==inp[::-1]:
    print("palindrome")
else:
    print('not palindrome')