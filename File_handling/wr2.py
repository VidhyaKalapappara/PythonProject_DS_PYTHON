#crete afile named fruits and read contents from that file and copy this into another file named bakset
f=open('fruits','r')
g=open('basket','w')
for i in f:
    g.write(i)