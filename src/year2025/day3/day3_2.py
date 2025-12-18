from pathlib import Path

BATTERIES_NUM = 12


def find_best_joltage(bank: str):
    prev_i = -1
    max_joltage: str = ""
    for bat in range(BATTERIES_NUM - 1, -1, -1):
        max_jol = "0"
        for i in range(prev_i + 1, len(bank) - bat):
            if bank[i] == "9":
                max_jol = bank[i]
                prev_i = i
                break
            if bank[i] > max_jol:
                max_jol = bank[i]
                prev_i = i
        max_joltage += max_jol

    return int(max_joltage)


if __name__ == "__main__":
    with open(Path(__file__).parent / "data.txt") as f:
        data = f.read().splitlines()

    best_joltages: list[int] = []
    for bank in data:
        best_joltages.append(find_best_joltage(bank))

    print(sum(best_joltages))
