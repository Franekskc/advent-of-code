import numpy as np

with open("data.txt", "r+") as file:
    raw_data = [x for x in file.read().splitlines()]

print(f"Pierwotne dane: {raw_data}")

data = raw_data.copy()
added_col = 0
added_row = 0

for i in range(0, len(raw_data)):
    # Kolumny
    galaxy = False
    for j in range(0, len(raw_data)):
        if raw_data[j][i] == '#':
            galaxy = True
            break
    if not galaxy:
        for j in range(0, len(raw_data[i]) + added_row):
            data[j] = data[j][:i + added_col] + '.' + data[j][i + added_col:]
        added_col += 1

    # Wiersze
    galaxy = False
    for j in range(0, len(raw_data[i])):
        if raw_data[i][j] == '#':
            galaxy = True
            break
    if not galaxy:
        data.insert(i + added_row, '.' * (len(raw_data[i]) + added_col))
        added_row += 1

print(f"Przerobione dane: {data}")
for row in data:
    print(row)

# Obliczenie współrzędnych galaktyk
galaxies = {}
counter = 1
for i in range(0, len(data)):
    for j in range(0, len(data[i])):
        if data[i][j] == '#':
            galaxies[counter] = [i, j]
            counter += 1

print(f"galaxies = {galaxies}")


result = 0
for i in range(1, len(galaxies) + 1):
    for j in range(i + 1, len(galaxies) + 1):
        print(abs(galaxies[i][0] - galaxies[j][0]) + abs(galaxies[i][1] - galaxies[j][1]))
        result += abs(galaxies[i][0] - galaxies[j][0]) + abs(galaxies[i][1] - galaxies[j][1])

# distances = {}
# for i in range(1, len(galaxies) + 1):
#     for j in range(i + 1, len(galaxies) + 1):
#         distances[i, j] = abs(galaxies[i][0] - galaxies[j][0]) + abs(galaxies[i][1] - galaxies[j][1])
# print(f"distances = {distances}")
#
# result = 0
# for i in distances:
#     result += i[1]
#
print(f"result = {result}")