#create a list of elements in the range of 1 to 100
#print the main list and sum of list
#print the list of even numbers and sum
#print the list of odd numbers and sum

# main_list=[]
# odd=[]
# even=[]
# for i in range(1,101):
#     main_list.append(i)
# print(f"list of numbers 1 to 100:main_list")
# print(f"sum of main list: {sum(main_list)}")
# for n in main_list:
#     if n%2==0:
#         even.append(n)
#     else:
#         odd.append(n)
# print(f"list of odd number is {odd}")
# print(f"sum of list of odd numbers: {sum(odd)}")
# print(f"list of even number is {even}")
# print(f"sum of list of even numbers: {sum(even)}")

main_list=[]
odd=[]
even=[]
for i in range(1,101):
    main_list.append(i)
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print(f"list of numbers 1 to 100:main_list")
print(f"sum of main list: {sum(main_list)}")
print(f"list of odd number is {odd}")
print(f"sum of list of odd numbers: {sum(odd)}")
print(f"list of even number is {even}")
print(f"sum of list of even numbers: {sum(even)}")

