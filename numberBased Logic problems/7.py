# Duck Number
#    A number that contains zero(s) but does not start with zero.
#    Example:
#    1203 → contains 0 (Valid)
#    0123 → starts with 0 (Invalid)
#    So, 1203 is a Duck number.
#    If no zero or starts with 0, print Not a Duck number.
#
num=int(input("enter number:"))
s_num=str(num)
if s_num[0]=='0' or '0' not in s_num:
    print("Not a Duck number")
else:
    print(f"{num} is a Duck number")
