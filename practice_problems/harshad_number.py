#harshad / Niven number
#an integer divisible by the sum of its digits in a given base (commonly base 10)
#function to find digit sum
def digit_sum(num):
    temp=num
    sum_of_digits=0
    while temp>0:
        digit=temp%10
        sum_of_digits+=digit
        temp//=10
    return sum_of_digits

#harshad number logic
n=int(input('enter any num:'))
s=digit_sum(n)
print('Harshad number' if s!=0 and n%digit_sum(n)==0 else "Not Harshad")

