f = open("input","r")
l = [line for line in f.readlines()]

n_row = len(l)

v = [0] * (len(l[0])-1)
row =  l[0][0]
print(row)

for row in l:
    for j in range(len(row)-1):
        v[j] += int(row[j])
        

print(n_row)
print(v)
gamma = [1 if i > (n_row/2) else 0 for i in v ]
print(gamma)
eps = [1 if i < (n_row/2) else 0 for i in v ]
print(eps)

gamma = int("".join(str(i) for i in gamma), base=2)
eps = int("".join(str(i) for i in eps), base=2)
print(gamma,"*", eps, " = ",gamma * eps)
