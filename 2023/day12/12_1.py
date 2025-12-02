import numpy as np

with open("data.txt", "r+") as file:
    raw_data = [x.split() for x in file.read().splitlines()]

print(f"Pierwotne dane: {raw_data}")

data = [[x[0].split('.'), x[1].split(',')] for x in raw_data ]
for i in range(len(data)):
    while '' in data[i][0]:
        data[i][0].remove('')
    for j in range(len(data[i][1])):
        data[i][1][j] = '#'*int(data[i][1][j])

print(f"Przerobione dane: {data}")

result = 0



print(f"result = {result}")