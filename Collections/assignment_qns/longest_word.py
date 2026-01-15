#3. find  the longest occurring word  in the list
#lst=['apple' , 'orange' , 'apple' , 'grapes' , 'apple', 'bananna']   --- o/p  will be apple  (repeated the most)

lst=['apple' , 'orange' , 'apple' , 'grapes' , 'apple', 'bananna']
ct=0
wrd=''
for i in lst:
    if lst.count(i)>ct:
        ct=lst.count(i)
        wrd=i
print(f"{wrd} repeated the most")