# 1 . Given an integer array nums of size n, return the number with the value closest to 0 in nums.
# If there are multiple answers, return the number with the largest value.
# Example 1:
# Input: nums = [-4,-2,1,4,8]
# Output: 1
# Thus, the closest number to 0 in the array is 1.
# Example 2:
# Input: nums = [2,-1,1]
# Output: 1
# Explanation: 1 and -1 are both the closest numbers to 0, so 1 being larger is returned.

nums=[2,-1,1]
lowest=100
l=[]
for i in nums:
    if abs(i)-0 < lowest:
        lowest = abs(i) - 0
    elif abs(i)-0 == lowest:
        l.append(i)

if not l:
    print(lowest)
else:
    print(max(l))


