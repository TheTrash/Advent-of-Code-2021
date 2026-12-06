f = open("input", "r")
fishes =  f.readline()
print(fishes)
fishes = [int(e) for e in fishes.split(",")]
print(fishes)
epochs = 64
for epoch in range(epochs):
    for i in range(len(fishes)):
        fishes[i] = (fishes[i]-1)
        if fishes[i] == -1:
            fishes[i] = 6
            fishes.append(8)
    #print(f"after {epoch} days: {fishes}")
t = len(fishes)
print(len(fishes))
