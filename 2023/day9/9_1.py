with open("data.txt", "r+") as file:
    raw_data = [x.split() for x in file.read().splitlines()]

print(f"Pierwotne dane: {raw_data}")

data = []
for row in raw_data:
    tmp_tab = []
    for element in row:
        tmp_tab.append(int(element))
    data.append(tmp_tab)

differences = []
for row in data:
    tmp_tab = [row]
    tab = []
    index = 0
    while set(tab) != {0}:
        tab = []
        for i in range(len(tmp_tab[index]) - 1):
            tab.append(tmp_tab[index][i+1]-tmp_tab[index][i])
        tmp_tab.append(tab)
        index += 1
    differences.append(tmp_tab)

print(differences)


result = 0
for difference in differences:
    difference[-1].append(0)
    for i in range(len(difference)-2, -1, -1):
        difference[i].append(difference[i][-1]+difference[i+1][-1])
    result += difference[0][-1]

print(result)

