import statistics as s
import numpy as np
f = open("input","r")
numbers = f.readline().split(",")
numbers = [int(n) for n in numbers]

coord = []
m = int(np.mean(numbers))
print(m)
fuel = 0
for op in range(0, m+5):
    #print(op)
    for n in numbers:
        fuel += abs(n - op)
    
    #print(fuel)
    coord.append(fuel)
    fuel = 0

mi = min(coord)
print(mi, coord.index(mi))