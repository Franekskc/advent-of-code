with open("data.txt", "r+") as file:
    data = [x.split(';') for x in file.read().splitlines()]


result = 0
for i in range(len(data)):
    r = 0
    g = 0
    b = 0
    for j in range(len(data[i])):
        data[i][j] = data[i][j].split(",")
        tmp = data[i][j][0].find(':')
        data[i][j][0] = data[i][j][0][tmp+1:]
        for z in range(len(data[i][j])):
            data[i][j][z] = data[i][j][z][1:]
            data[i][j][z] = data[i][j][z].split(" ")
            for _ in range(len(data[i][j][z])):
                if data[i][j][z][1] == 'red':
                    if int(data[i][j][z][0]) > r:
                        r = int(data[i][j][z][0])
                elif data[i][j][z][1] == 'green':
                    if int(data[i][j][z][0]) > g:
                        g = int(data[i][j][z][0])
                elif data[i][j][z][1] == 'blue':
                    if int(data[i][j][z][0]) > b:
                        b = int(data[i][j][z][0])
    result += r*g*b

print(result)