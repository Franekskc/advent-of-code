import time
from re import finditer

with open("data.txt", "r+") as file:
    raw_data = file.read().splitlines()

data = []
tmp = []
for i in range(len(raw_data)):
    if raw_data[i] == '':
        data.append(tmp)
        tmp = []
    else:
        for m in finditer(r'\d+', raw_data[i]):
            tmp.append(m[0])
data.append(tmp)

locations = []
for x in range(0, len(data[0]), 2):
    print(x)
    for seed in range(int(data[0][x]), int(data[0][x]) + int(data[0][x + 1])):
        for i in range(1, 8):
            for j in range(0, len(data[i]), 3):
                if int(data[i][j + 1]) <= int(seed) <= int(data[i][j + 1]) + int(data[i][j + 2]):
                    seed = (int(seed) - int(data[i][j + 1])) + int(data[i][j])
                    break
        locations.append(int(seed))


print(min(locations))
