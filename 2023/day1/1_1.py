with open("data.txt", "r+") as file:
    data = file.read().splitlines()

cal_values = []
for line in data:
    tmp = []
    for letter in line:
        if '0' <= letter <= '9':
            tmp.append(int(letter))
    cal_values.append(tmp[0] * 10 + tmp[-1])

print(sum(cal_values))
