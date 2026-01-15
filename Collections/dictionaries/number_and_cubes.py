# 3. Create a dictionary of even numbers from 2 to 10 and their cubes
even={}
for i in range(1,11):
    if i%2==0:
        even[i]=i**3
print(even)
