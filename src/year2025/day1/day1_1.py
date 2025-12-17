from pathlib import Path

with open(Path(__file__).parent / "data.txt") as f:
    data = f.read().splitlines()

number = 50
password = 0
for el in data:
    if el[0] == "L":
        number -= int(el[1:])
    else:
        number += int(el[1:])

    number %= 100
    if number == 0:
        password += 1

print(password)
