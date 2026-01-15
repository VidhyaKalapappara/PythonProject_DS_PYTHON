#7.Password Strength Checker

# Define check_password(password)
# If length < 6 → "Weak"
# If 6–10 → "Medium"
# If > 10 → "Strong"
# def check_password(pw):
#     l=len(pw)
#     if l<6:
#         print("Weak")
#     elif 6<=l<=10:
#         print("Medium")
#     else:
#         print("Strong")
# check_password("vidhya328vidvid")

def check_password(pw):
    l=len(pw)
    if l<6:
        return "Weak"
    elif 6<=l<=10:
        return "Medium"
    else:
        return "Strong"
print(check_password("vidhya328vidvid"))
