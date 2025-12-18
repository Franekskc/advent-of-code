from pathlib import Path


def find_invalid(start: str, end: str):
    invalids = []
    for num in range(int(start), int(end) + 1):
        num_str = str(num)
        if len(num_str) % 2 == 1:
            continue
        left = num_str[: len(num_str) // 2]
        right = num_str[len(num_str) // 2 :]
        if left == right:
            invalids.append(num)
    return invalids


if __name__ == "__main__":
    with open(Path(__file__).parent / "data.txt") as f:
        ranges = f.read().split(",")
    data = []
    for rang in ranges:
        rang_sep = rang.split("-")
        data.append({"start": rang_sep[0], "end": rang_sep[1]})
    invalid_ids = []
    for rang in data:
        invalid_ids.extend(find_invalid(rang["start"], rang["end"]))

    print(sum(invalid_ids))