#count smith in a range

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




def count_smith(start, end):
    count = 0

    for num in range(start, end + 1):
        if num <= 1 or is_prime(num):
            continue

        ds = digit_sum(num)
        factors = prime_factors(num)

        fs = 0
        for f in factors:
            fs += digit_sum(f)

        if ds == fs:
            print(num)
            count += 1

    return count

a = int(input("Enter start: "))
b = int(input("Enter end: "))

print("Smith numbers count:", count_smith(a, b))