def to_tuple(s):
    dir, val = s.split()
    return ( dir, int(val))


f = open("input", "r")
l = [to_tuple(n) for n in f.readlines()]

# forward down
h = 0 # horizontal
d = 0 #depth

for t in l:
    if t[0] == "up":
        d-=t[1]
    if t[0] == "down":
        d+=t[1]
    if t[0] == "forward":
        h+=t[1]

print(h*d)