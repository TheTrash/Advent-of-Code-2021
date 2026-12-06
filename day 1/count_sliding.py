import sys
f = open("input", "r")
l = [int(n) for n in f.readlines()]
#print(l)
c = 0
t = [0,sum(l[0:2])]

for i in range(1,len(l)-1):
    print(l[i-1:i+2])
    tmp = sum(l[i-1:i+2])
    
    if t[i] < tmp:
        c+=1
        print(tmp, " increased")
    elif t[i] == tmp:
        print(tmp,  "no change")
    else:
        print(tmp, " decreased")
    t.append(tmp)
print(c)