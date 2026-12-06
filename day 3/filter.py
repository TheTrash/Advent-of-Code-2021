f = open("input","r")
fi = [line for line in f.readlines()]


## Oxigen - un brutale reset 
l = fi
n_row = len(l)
v = [0] * (len(l[0])-1)

j=0
while n_row > 1:
    for row in l:
        v[j] += int(row[j])

    if v[j] >= (n_row/2):
        l = [row for row in l if row[j] == "1"]
    else:
        l = [row for row in l if row[j] == "0"]
    n_row = len(l)
    j+=1
    print(n_row, j)

oxigen = l
print(oxigen)

## CO2 - un brutale reset 
l = fi
n_row = len(l)
v = [0] * (len(l[0])-1)

j=0
while n_row > 1:
    for row in l:
        v[j] += int(row[j])

    if v[j] >= (n_row/2):
        l = [row for row in l if row[j] == "0"]
    else:
        l = [row for row in l if row[j] == "1"]
    n_row = len(l)
    j+=1
    print(n_row, j)

co2 = l
print(co2)

#### output ####
oxigen = int("".join(str(i) for i in oxigen), base=2)
co2 = int("".join(str(i) for i in co2), base=2)
print(oxigen,"*", co2, " = ",co2 * oxigen)
