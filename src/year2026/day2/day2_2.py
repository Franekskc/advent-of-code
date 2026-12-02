from collections import Counter
from pathlib import Path


def main(program: str):
    path = "oygbvr"

    distance_map: dict[tuple[str, str], int] = {}
    colors_indexes: dict[str, int] = {col: path.index(col) for col in path}

    for i in range(len(path)):
        for j in range(len(path)):
            distance_map[path[i], path[j]] = (
                colors_indexes[path[j]] - colors_indexes[path[i]]
            ) % len(path) or len(path)

    data_col_count = Counter(program)
    mod_program = ""
    for col in path[::-1]:
        mod_program += col * data_col_count[col]

    distance = 0

    cur = "r"
    for i in range(len(mod_program)):
        distance += distance_map[cur, mod_program[i]]
        cur = mod_program[i]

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
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_main(program: str, distance: int):
    assert main(program) == distance
