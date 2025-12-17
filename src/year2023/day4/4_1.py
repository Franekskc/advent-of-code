from re import finditer

with open("data.txt", "r+") as file:
    data = file.read().splitlines()

num_in_row = []
for r, row in enumerate(data):
    counter = 0
    tmp = []
    for m in finditer(r'\d+', row):
        if counter != 0:
             tmp.append(m[0])
        counter += 1
    num_in_row.append(tmp)

sum = 0
for r, row in enumerate(num_in_row):
    win_number = 0
    for i in range(10):
        if row[i] in row[10:]:
            win_number += 1
    if win_number > 0:
        sum += 2**(win_number-1)

print(sum)
