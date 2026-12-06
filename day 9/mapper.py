f = open("input", "r")
files = [n for n in f.readlines()]

def check_neigh(i,j):
    n = m[i][j]
    c=0
    
    for a in range(i-1,i+2):
        if a != i and n < m[a][j]:
            c+=1
    for b in range(j-1,j+2):
        if b != j and n < m[i][b]:
            c+=1
    print(i,j, "  ", c)
    if c > 2:
        return True
    else:
        return False

m = []
for row in files:
    tmp = []
    for i in str(row)[:-1]:
        tmp.append(int(i))
    m.append(tmp)

for i in range(1,len(m)-1):
    for j in range(1,len(m[0])-1):
        #print(i,j)
        if(check_neigh(i,j) == True):
            print(m[i][j])


