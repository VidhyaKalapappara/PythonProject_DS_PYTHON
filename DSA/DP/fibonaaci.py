#memoization= recursion+storage approaach
def fibonaaci_1(n,ht={0:0,1:1}):
    if n in ht:
        return ht[n]
    else:
        ht[n]=fibonaaci_1(n-1,ht)+fibonaaci_1(n-2,ht)
        return ht[n]
print(fibonaaci_1(10))
#TIME COMPLEXITY=O(n)
#SPACE COMPLEXITY=O(n)

#Tabulation approach
def fib(n):
    dp=[0]*(n+1) #fills table with zeroes first

    if n>0:
        dp[1]=1

    count=1
    while count<n:
        count+=1
        dp[count]= dp[count-1] + dp[count-2]
    return dp[n]
print(fib(10))
#TIME COMPLEXITY=O(n)
#SPACE COMPLEXITY=O(1) only use 3 variables to calculate nth no of fibonacci

#method 3
def fibo(n):
    if n<1: return n
    prev=0
    curr=1
    counter=1
    while counter<n:
        next=prev + curr
        counter+=1
        prev=curr
        curr=next
    return curr
print(fibo(11))
#TIME COMPLEXITY=O(n)
#SPACE COMPLEXITY=O(1) only use 3 variables to calculate nth no of fibonacci