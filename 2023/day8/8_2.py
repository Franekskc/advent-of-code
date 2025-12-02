with open("data.txt", "r+") as file:
    raw_data = [x.split() for x in file.read().splitlines()]

print(f"Pierwotne dane: {raw_data}")

dict = {}

# Przerobienie danych
for i in range(2,len(raw_data)):
    dict[raw_data[i][0]] = [raw_data[i][2][1:4],raw_data[i][3][:3]]

print(f"Przerobione dane: {dict}")

counter = 0
elements = []
for i in dict:
    if i[2] == "A":
        elements.append(i)

print(elements)

dir_i = 0
while True:
    visited = []
    counter += 1
    for i in elements:
        if raw_data[0][0][dir_i] == 'L':
            next = dict[i][0]
        else:
            next = dict[i][1]
        visited.append(next)
    tmp_counter = 0

    for element in visited:
        if element[2] == 'Z':
            tmp_counter += 1
    if tmp_counter == len(visited):
        break

    dir_i += 1
    dir_i %= len(raw_data[0][0])

    elements = visited

print(counter)






