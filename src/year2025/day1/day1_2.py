from pathlib import Path

import pytest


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


@pytest.mark.parametrize(
    "start,end,expected",
    [
        (-30, 10, 1),
        (-30, -10, 0),
        (-30, 0, 1),
        (-130, 10, 2),
        (-130, -100, 1),
        (-130, -101, 0),
        (-130, -99, 1),
        (-130, 200, 4),
        (0, 10, 0),
        (0, 99, 0),
        (0, 100, 1),
        (0, 0, 0),
        (0, 670, 6),
        (0, -1, 0),
        (0, -100, 1),
        (0, -99, 0),
        (0, -101, 1),
        (101, -101, 3),
        (101, 0, 2),
        (101, 1, 1),
    ],
)
def test_calculate_passes(start, end, expected):
    assert calculate_passes(end, start) == expected
