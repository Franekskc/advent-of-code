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
for seed in data[0]:
    for i in range(1, 8):
        for j in range(0, len(data[i]), 3):
            if int(data[i][j + 1]) <= int(seed) <= int(data[i][j + 1]) + int(data[i][j + 2]):
                seed = (int(seed) - int(data[i][j + 1])) + int(data[i][j])
                break
    locations.append(seed)

print(locations)
print(min(locations))
