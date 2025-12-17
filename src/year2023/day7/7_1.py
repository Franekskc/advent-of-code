def return_worse(a,b):
    print(a,b)
    if len(set(a)) < len(set(b)):
        return b
    elif len(set(a)) > len(set(b)):
        return a
    else:
        A = []
        B = []
        for i in range(5):
            A.append(a.count(a[i]))
            B.append(b.count(b[i]))
        A.sort(reverse=True)
        B.sort(reverse=True)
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

symbols = "AKQJT98765432"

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

print(result)


