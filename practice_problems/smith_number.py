#smith number
#A Smith number is a composite number for which the sum of its digits equals the sum of the digits of its prime factors (excluding 1)
def prime_factors(n):#function to get prime factors of a number
    factors=[]
    i=2
    while i*i <=n:
        while n%i==0:
            factors.append(i)
            n//=i
        i+=1
    if n>1:
        factors.append(n)
    return factors

def digit_sum(n):#function for digit sum
    sum_of_digits=0
    temp=n
    while temp>0:
        rem=temp%10
        sum_of_digits+=rem
        temp//=10
    return sum_of_digits

def is_prime(n):#to check prime
    if n<=1:
        return False
    for i in range(2,int(n**0.5)+1):
        if n % i==0:
            return False
    return True

n=int(input("Enter any number:"))
#smith logic
if n<=1 or is_prime(n):#Because Smith number is defined only for composite numbers.
    print("not smith")
else:
    ds=digit_sum(n)#to store digit sum
    factors=prime_factors(n)
    fs=0 #to store prime factors sum
    for i in factors:
        fs+=digit_sum(i)
    if ds==fs:
        print("smith number")
    else:
        print("not smith")





