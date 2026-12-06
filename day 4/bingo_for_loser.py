import numpy as np
from numpy.lib.index_tricks import index_exp
f = open("input","r")
extraction = f.readline().replace("\n","").split(",")
print(extraction)
print("===========")
tables = []
index = 0

while True:
    tmp = f.readline()
    if not tmp:
        break

    table = []
    for i in range(5):
        row = f.readline().replace("\n","").split()
        row.append(0)
        table.append(row)
    #print(table)
    tables.append(table)



def finder(tables,extraction):
    v = [0]*(len(tables))
    win = False
    index = 0
    t = 0
    
    for ex in extraction:
        for table in tables:
            for row in table:
                if ex in row[:len(row)-1]:
                    row[-1]+=1
                    if row[-1] == 5 and v[tables.index(table)] == 0:
                        v[tables.index(table)] = ex
                        break
            if v[tables.index(table)] != 0:
                break
    


    #tmp = [ extraction.index(e) for e in v if e]
    print(v)
    #print(tmp)
    #print(max(tmp))
    return 

winner, ex = finder(tables,extraction)
print(ex)
#print(winner)

index = extraction.index(ex)+1

sum = 0
for col in range(len(winner)):
    for row in range(len(winner[0])-1):
        if winner[col][row] in extraction[0:index+1]:
            winner[col][row] = 0
        else:
            sum += int(winner[col][row])
#print(sum)
print(sum, " ", ex, "=", sum*int(ex))