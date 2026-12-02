from pathlib import Path


def main(program: str):
    path = "roygbv"

    distance_map: dict[tuple[str, str], int] = {}
    colors_indexes: dict[str, int] = {col: path.index(col) for col in path}

    for i in range(len(path)):
        for j in range(len(path)):
            distance_map[path[i], path[j]] = (
                colors_indexes[path[j]] - colors_indexes[path[i]]
            ) % len(path) or len(path)

    distance = 0

    cur = "r"
    for i in range(len(program)):
        distance += distance_map[cur, program[i]]
        cur = program[i]

    return distance


if __name__ == "__main__":
    with open(Path(__file__).parent / "data.txt") as f:
        program = f.read()

    print(main(program))

#############################################

import pytest


@pytest.mark.parametrize(
    ["program", "distance"],
    [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_main(program: str, distance: int):
    assert main(program) == distance
