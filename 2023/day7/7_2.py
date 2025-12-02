def return_worse(a,b):
    print(a,b)
    aj = 0
    bj = 0
    if a.count("J") != 0:
        if a != "JJJJJ":
            aj = 1
    if b.count("J") != 0:
        if b != "JJJJJ":
            bj = 1
    if len(set(a)) - aj < len(set(b)) - bj:
        return b
    elif len(set(a)) - aj > len(set(b)) - bj:
        return a
    else:
        A = [0]
        aj = 0
        B = [0]
        bj = 0
        for i in range(5):
            if a[i] == "J":
                aj += 1
            else:
                A.append(a.count(a[i]))

            if b[i] == "J":
                bj += 1
            else:
                B.append(b.count(b[i]))
        A.sort(reverse=True)
        B.sort(reverse=True)
        A[0] += aj
        B[0] += bj
        if A[0] > B[0]:
            return b
        elif A[0] < B[0]:
            return a
        else:
            for i in range(5):
                if symbols.index(a[i]) < symbols.index(b[i]):
                    return b
                elif symbols.index(a[i]) > symbols.index(b[i]):
                    return a
        print("EQUAL")

with open("data.txt", "r+") as file:
    raw_data = [x.split() for x in file.read().splitlines()]

print(raw_data)

symbols = "AKQT98765432J"

result = 0
for i in range(len(raw_data)):
    worst = "AAAAA"
    value = 0
    index = 0
    for j in range(len(raw_data)):
        worst = return_worse(worst, raw_data[j][0])
        print(f"worse = {worst}")
        if worst == raw_data[j][0]:
            value = int(raw_data[j][1])
            index = j
    raw_data.pop(index)
    print(raw_data)
    result += value*(i+1)
    print(f"result = {result}")



