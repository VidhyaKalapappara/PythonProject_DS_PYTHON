def prime_factors(num):
    factors=[] #list to store prime factors of a number
    i=2 #start from smallest prime
    #If n has a factor larger than √n, the other factor is already smaller.
    while i * i <= num:
        while num %i ==0: #start dividing from 2
            factors.append(i)
            num//=i
        i+=1
    if num>1: #it also a prime factor...so add it to the list
        factors.append(n)
    return factors
n=int(input("Enter number:"))
print(prime_factors(n))



