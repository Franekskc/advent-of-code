from pathlib import Path


def read_ranges(ranges: list[str]) -> list[tuple[int]]:
    result_list = []
    for range_ in ranges:
        start, end = range_.split("-")
        result_list.append((int(start), int(end)))
    return result_list


if __name__ == "__main__":
    with open(Path(__file__).parent / "data.txt") as f:
        data: list[str] = f.read().splitlines()

    sep_i = data.index("")
    raw_ranges = data[:sep_i]
    numbers = data[sep_i + 1 :]

    ranges = read_ranges(raw_ranges)
    counter = 0
    for num in numbers:
        for range_ in ranges:
            if range_[0] <= int(num) <= range_[1]:
                counter += 1
                break

    print(counter)
