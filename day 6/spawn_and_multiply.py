f = open("input", "r")
fishes =  f.readline()
print(fishes)
epochs = 256

fishes = [int(e) for e in fishes.split(",")]
age = [0]*9
for fish in fishes:
    age[fish]+=1
print(age)

for epoch in range(epochs):
    tmp = age[1:] + age[:1]
    tmp[6] += age[0]
    #print(f"after {epoch} days: {sum(age)} fishes, {age}")
    age = tmp
    
##print(f"Last epoch {epoch} days: {sum(age)} fishes, {age}")
print(sum(age))