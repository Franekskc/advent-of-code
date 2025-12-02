import time
import numpy
import numpy as np

with open("data.txt", "r+") as file:
    raw_data = [x for x in file.read().splitlines()]

# print(f"Pierwotne dane: {raw_data}")

factor = 1000000
data = raw_data.copy()

rows = np.ones(len(data), dtype=int)
columns = np.ones(len(data[0]), dtype=int)

for i in range(0, len(raw_data)):
    # Kolumny
    galaxy = False
    for j in range(0, len(raw_data)):
        if raw_data[j][i] == '#':
            galaxy = True
            break
    if not galaxy:
        columns[i] = factor

    # Wiersze
    galaxy = False
    for j in range(0, len(raw_data[i])):
        if raw_data[i][j] == '#':
            galaxy = True
            break
    if not galaxy:
        rows[i] = factor
# print(columns)
# print(f"Przerobione dane: {data}")
# for row in data:
#     print(row)

# Obliczenie współrzędnych galaktyk
galaxies = {}
counter = 1
for i in range(0, len(data)):
    for j in range(0, len(data[i])):
        if data[i][j] == '#':
            galaxies[counter] = [i, j]
            counter += 1

# print(f"galaxies = {galaxies}")


result = 0.0
for i in range(1, len(galaxies) + 1):
    for j in range(i + 1, len(galaxies) + 1):
        tmp_sum = 0
        # Wiersze
        if galaxies[i][0] < galaxies[j][0]:
            for z in range(galaxies[i][0]+1,  galaxies[j][0]+1):
                tmp_sum += rows[z]
        else:
            for z in range(galaxies[i][0]-1,  galaxies[j][0]-1, -1):
                tmp_sum += rows[z]

        # Kolumny
        if galaxies[i][1] < galaxies[j][1]:
            for z in range(galaxies[i][1]+1,  galaxies[j][1]+1):
                tmp_sum += columns[z]
        else:
            for z in range(galaxies[i][1]-1,  galaxies[j][1]-1, -1):
                tmp_sum += columns[z]

        result += tmp_sum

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