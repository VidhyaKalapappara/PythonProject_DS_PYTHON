 # # 8. Given a dictionary with names and ages:
# ages = {"Rahul": 21, "Neha": 23, "Arjun": 20}
# # Task: Find and print the youngest person's name

ages = {"Rahul": 21, "Neha": 23, "Arjun": 20}
# low=100
# for i in ages:
#     if ages[i]<low:
#         low=ages[i]
# for i in ages:
#     if low== ages[i]:
#         print(i)

l=min(ages.values())
for i in ages:
    if ages[i]==l:
        print(i)































