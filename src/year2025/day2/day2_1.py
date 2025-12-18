from pathlib import Path


def find_invalid(start: str, end: str):
    invalids = []
    for num in range(int(start), int(end) + 1):
        num_str = str(num)
        max_pattern_len = len(num_str) // 2
        for pattern_len in range(1, max_pattern_len + 1):
            if len(num_str) % pattern_len != 0:
                continue
            for i in range(pattern_len, len(num_str)-pattern_len+1, pattern_len):
                if num_str[i-pattern_len:i] != num_str[i:i+pattern_len]:
                    break
            else:
                invalids.append(num)
                break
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