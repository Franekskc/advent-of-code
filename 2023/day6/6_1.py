from re import finditer
import math

with open("data.txt", "r+") as file:
    raw_data = file.read().splitlines()

data = []
for row in raw_data:
    tmp = []
    for m in finditer(r'\d+', row):
        tmp.append(m[0])

    data.append("".join(tmp))
print(data)

results = []

tmp = []
for i in range(1, int(data[0])):
    tmp.append(i * (int(data[0])-i))
results.append(sum(x > int(data[1]) for x in tmp))

print(results)

