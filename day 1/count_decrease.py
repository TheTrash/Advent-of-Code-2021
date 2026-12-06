f = open("input", "r")
l = [int(n) for n in f.readlines()]

c = 0
for i in range(0,len(l)-1):
    if l[i] - l[i+1] < 0:
        c+=1
print(c)





