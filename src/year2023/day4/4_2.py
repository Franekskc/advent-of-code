from re import finditer

with open("data.txt", "r+") as file:
    data = file.read().splitlines()

num_in_row = {}
for r, row in enumerate(data):
    counter = 0
    tmp = []
    for m in finditer(r'\d+', row):
        if counter != 0:
             tmp.append(m[0])
        counter += 1
    num_in_row[r] = [tmp,1]
print(num_in_row)

for i in range(len(num_in_row)):
    print(num_in_row[i][0])
    win_number = 0
    for j in range(10):
        if num_in_row[i][0][j] in num_in_row[i][0][10:]:
            win_number += 1
    for j in range(1, win_number+1):
        num_in_row[i+j][1] += 1 * num_in_row[i][1]

print(sum(num_in_row[i][1] for i in range(len(num_in_row))))
