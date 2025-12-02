def find_element(element, data):
    for i in range(1, len(data)):
        if data[i][0] == element:
            return i

with open("data.txt", "r+") as file:
    raw_data = [x.split() for x in file.read().splitlines()]

print(f"Pierwotne dane: {raw_data}")
data = []
data.append(raw_data[0])

# Przerobienie danych
for i in range(2,len(raw_data)):
    tmp = []
    tmp.append(raw_data[i][0])
    tmp.append(raw_data[i][2][1:4])
    tmp.append(raw_data[i][3][:3])
    data.append(tmp)

print(f"Przerobione dane: {data}")

visited = []
next = find_element("AAA", data)
dir_i = 0
while "ZZZ" not in visited:
    print(data[next][0])
    visited.append(data[next][0])
    if data[0][0][dir_i] == 'L':
        next = find_element(data[next][1],data)
    else:
        next = find_element(data[next][2], data)
    dir_i += 1
    dir_i %= len(data[0][0])

print(len(visited)-1)






