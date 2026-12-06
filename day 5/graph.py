f = open("input","r")
nodes = [ l.replace("\n","").split(" ") for l in f.readlines()]
nodes = [ [line[0].split(","), line[2].split(",")]for line in nodes]
print(len(nodes))
max = 0
for node in nodes:
    for item in node:
        for i in item:
            if int(i) > max:
                max = int(i)
print(max)
m = []
for i in range(max+1):
    tmp = []
    for j in range(max+1):
        tmp.append(0)
    m.append(tmp)

def make_path(a,b):
    a = int(a)
    b = int(b)
    if a < b:
        return a,b
    else:
        return b,a

def make_digonal(a1,b1,a2,b2):
    print(a1,b1, " " , a2,b2)
        
    if a1 < a2:
        return a2,b2,a1,b1
    else:
        return a1,b1,a2,b2


for node in nodes:
    #print(node)
    start = 0
    stop = 0
    asse = 0
    if node[0][0] == node[1][0]:
        asse = int(node[0][0])
        start, stop = make_path(node[0][1],node[1][1])
        for i in range(start,stop+1):
            m[i][asse]+=1
    elif node[0][1] == node[1][1]:
        asse = int(node[0][1])
        start,stop = make_path(node[0][0],node[1][0])    
        for i in range(start,stop+1):
            #print(i,asse)
            m[asse][i]+=1
    else:
        a1, b1, a2, b2 = ( int(node[0][1]),int(node[1][1]),int(node[0][0]),int(node[1][0]))
        print("[", a1,",",b1,"] [" ,b1,",",b2,"]")
        for i,j in zip(range(a1,a2+1),range(b1,b2+1)):
            print(i,j)
            m[i][j]+=1
                
                


c=0
for row in m:
    print(row)
    for e in row:
        if e > 1:
            c+=1 
print(c)