class Pipe:
    def __init__(self, left, right, up, down):
        self.left = left
        self.right = right
        self.up = up
        self.down = down


with open("data.txt", "r+") as file:
    raw_data = [x for x in file.read().splitlines()]

print(f"Pierwotne dane: {raw_data}")

start_pos = []
data = []
for i, row in enumerate(raw_data):
    tmp_tab = []
    for j, element in enumerate(row):
        if element == '.':
            tmp_tab.append(Pipe(False, False, False, False))
        elif element == '|':
            tmp_tab.append(Pipe(False, False, True, True))
        elif element == '-':
            tmp_tab.append(Pipe(True, True, False, False))
        elif element == 'L':
            tmp_tab.append(Pipe(False, True, True, False))
        elif element == 'J':
            tmp_tab.append(Pipe(True, False, True, False))
        elif element == '7':
            tmp_tab.append(Pipe(True, False, False, True))
        elif element == 'F':
            tmp_tab.append(Pipe(False, True, False, True))
        elif element == 'S':
            tmp_tab.append("start")
            start_pos = [i, j]
    data.append(tmp_tab)

print(f"Przerobione dane: {data}")

i = start_pos[0]
j = start_pos[1]
prev = None
if i != len(data) - 1 and data[i + 1][j].up:
    i += 1
    prev = "UP"
elif i != 0 and data[i - 1][j].down:
    i -= 1
    prev = "DOWN"
elif j != 0 and data[i][j - 1].right:
    j -= 1
    prev = "RIGHT"
elif j != len(data) - 1 and data[i][j + 1].left:
    j += 1
    prev = "LEFT"

counter = 1
while data[i][j] != "start":
    counter += 1
    if data[i][j].down and prev != "DOWN" and i != len(data) - 1 and data[i + 1][j] != "start" and data[i + 1][j].up:
        i += 1
        prev = "UP"
    elif data[i][j].up and prev != "UP" and i != 0 and data[i - 1][j] != "start" and data[i - 1][j].down:
        i -= 1
        prev = "DOWN"
    elif data[i][j].left and prev != "LEFT" and j != 0 and data[i][j - 1] != "start" and data[i][j - 1].right:
        j -= 1
        prev = "RIGHT"
    elif data[i][j].right and prev != "RIGHT" and j != len(data) - 1 and data[i][j + 1] != "start" and data[i][j + 1].left:
        j += 1
        prev = "LEFT"
    else:
        break


print(f"Wynik: {counter // 2}")
