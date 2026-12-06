def to_tuple(s):
    dir, val = s.split()
    return ( dir, int(val))


f = open("input", "r")
l = [to_tuple(n) for n in f.readlines()]

# forward down
h = 0 # horizontal
d = 0 #depth
a = 0

for t in l:
    if t[0] == "up":
        a-=t[1]
    if t[0] == "down":
        a+=t[1]
    if t[0] == "forward":
        h+=t[1]
        d+=t[1]*a

print(h*d)