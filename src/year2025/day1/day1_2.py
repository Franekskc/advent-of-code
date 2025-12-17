from pathlib import Path

def calculate_passes(num, start_num):
    if num == start_num:
        return 0
    if num > start_num:
        return num // 100 - start_num // 100
    else:
        return (start_num - 1) // 100 - (num - 1) // 100

if __name__ == "__main__":
    with open(Path(__file__).parent / "data.txt") as f:
        data = f.read().splitlines()
    number = 50
    password = 0
    for el in data:
        start_number = number
        if el[0] == "L":
            number -= int(el[1:])
        else:
            number += int(el[1:])
        
        password += calculate_passes(number, start_number)
    print(password)

