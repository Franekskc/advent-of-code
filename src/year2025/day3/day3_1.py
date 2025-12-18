from pathlib import Path


def find_best_joltage(bank: str):
    max_jol1 = "0"
    for i in range(len(bank) - 1):
        if bank[i] == "9":
            max_jol1 = bank[i]
            i_save = i
            break
        if bank[i] > max_jol1:
            max_jol1 = bank[i]
            i_save = i

    max_jol2 = "0"
    for j in range(i_save + 1, len(bank)):
        if bank[j] == "9":
            max_jol2 = bank[j]
            break
        if bank[j] > max_jol2:
            max_jol2 = bank[j]

    return int(max_jol1 + max_jol2)


if __name__ == "__main__":
    with open(Path(__file__).parent / "data.txt") as f:
        data = f.read().splitlines()

    best_joltages: list[int] = []
    for bank in data:
        best_joltages.append(find_best_joltage(bank))

    print(sum(best_joltages))
