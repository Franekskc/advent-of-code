import pytest
from src.year2025.day1.day1_2 import calculate_passes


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
    result = calculate_passes(end, start)

    assert result == expected
