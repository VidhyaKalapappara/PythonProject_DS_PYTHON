#input total mark of a student out of 500.read 5 subjects mark from the user.calculate percentage.
#if %>80 a grade
#%=70-80 b
#60-70 c
#50-60 d
#below 50 fail
s1=int(input("enter mark of sub 1:"))
s2=int(input("enter mark of sub 2:"))
s3=int(input("enter mark of sub 3:"))
s4=int(input("enter mark of sub 4:"))
s5=int(input("enter mark of sub 5:"))
std_mark=s1+s2+s3+s4+s5
percent=std_mark/500 *100
if percent >80:
    print(f"{percent} is A grade")
elif  percent >70:
    print(f"{percent} is B grade")
elif percent >60:
    print(f"{percent} is C grade")
elif percent >50:
    print(f"{percent} is D grade")
else:
    print(f"{percent} is failed")


