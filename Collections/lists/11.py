# You are given a list of integers, num_list, which represents a consecutive number series. In
# this list:
# There is one repeated number.
# There is one missing number.
# Your task is to write a Python function to:
# • Identify the repeated number.
# • Identify the missing number.
# • Calculate the sum of the repeated and missing numbers
# Example 1:
# num_list = [1, 1, 3, 4]
# Output: 3 (Repeated number: 1, Missing number: 2, Sum: 1 + 2 = 3)
# Example 2:
# num_list = [1, 2, 2, 4]
# Output: 5 (Repeated number: 2, Missing number: 3, Sum: 2 + 3 = 5)
# Example 3:
# num_list = [2, 3, 3, 5]
# Output: 7 (Repeated number: 3, Missing number: 4, Sum: 3 + 4 = 7)

l=[1, 2, 2, 4]
f=l[0]#1 #2 #3
r_n=0
m_n=0
for i in range(len(l)):#0 to 3
    if f!=l[i]:#1
        m_n=f
        r_n=l[i]
    f+=1
print(f"repeated number is:{r_n}, missing number is:{m_n}, sum of both is {r_n+m_n}")

l1=[]
for i in l:
    if i in l2:
        print(f"repeated number is: {i}, missing number is {i+1}, sum is {2*i+1}")
    else:
        l2.append(i)
