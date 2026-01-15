#  13. Create email addresses from names
#
# Question: Use map() and lambda to convert a list of full names into lowercase Gmail addresses (firstname + lastname@gmail.com).
# Example data:
#
# names = ["Arjun Das", "Meera K Nair", "Vishnu R"]
# # Expected → ['arjundas@gmail.com', 'meeraknair@gmail.com', 'vishnur@gmail.com']
names = ["Arjun Das", "Meera K Nair", "Vishnu R"]
f=list(map(lambda x:x.lower().replace(" ","") +'@gmail.com',names))
print(f)
p=list(map(lambda x:"".join(x.lower().split()) +'@gmail.com',names))
print(p)