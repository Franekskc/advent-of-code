from pathlib import Path


def read_ranges(ranges: list[str]) -> list[list[int]]:
    result_list = []
    for range_ in ranges:
        start, end = range_.split("-")
        result_list.append([int(start), int(end)])
    return result_list


def concatenate_ranges(ranges: list[list[int]]) -> list[list[int]]:
    ranges = ranges.copy()
    new_ranges = []
    while len(ranges) > 0:
        range_ = ranges[0]
        ranges.pop(0)

        if len(new_ranges) > 0:
            for i in range(len(new_ranges)):
                new_range = new_ranges[i]
                if range_[0] <= new_range[0] and range_[1] >= new_range[1]:
                    new_ranges[i] = range_
                    break
                elif range_[0] > new_range[0] and range_[1] < new_range[1]:
                    break
                elif range_[0] <= new_range[0] and range_[1] >= new_range[0]:
                    new_ranges[i][0] = range_[0]
                    break
                elif range_[0] <= new_range[1] and range_[1] >= new_range[1]:
                    new_ranges[i][1] = range_[1]
                    break
            else:
                new_ranges.append(range_)
        else:
            new_ranges.append(range_)

    return new_ranges


def count_ids(ranges: list[list[int]]) -> int:
    counter = 0
    for range_ in ranges:
        counter += range_[1] - range_[0] + 1

    return counter


if __name__ == "__main__":
    with open(Path(__file__).parent / "data.txt") as f:
        data: list[str] = f.read().splitlines()

    sep_i = data.index("")
    raw_ranges = data[:sep_i]

    ranges = read_ranges(raw_ranges)
    last_concatenated_ranges = ranges.copy()
    concatenated_ranges = concatenate_ranges(ranges)

    # Concatenating as long as they cannot be concatenated anymore
    while concatenated_ranges != last_concatenated_ranges:
        last_concatenated_ranges = concatenated_ranges.copy()
        concatenated_ranges = concatenate_ranges(last_concatenated_ranges)

    counter = count_ids(concatenated_ranges)

    print(counter)
