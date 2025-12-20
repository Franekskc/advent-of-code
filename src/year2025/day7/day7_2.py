from pathlib import Path

import numpy as np


def resurse_beam(
    matrix: np.ndarray,
    start_coords: tuple[int, int],
    subtrees: dict[tuple[int, int], int],
) -> int:
    def subtree(coords: tuple[int, int]):
        if coords not in subtrees:
            subtrees[coords] = resurse_beam(matrix, coords, subtrees)
        return subtrees[coords]

    counter = 0

    start_i, start_j = start_coords

    for i in range(start_i + 1, matrix.shape[0]):
        if matrix[i, start_j] == "^":
            counter += subtree((i, start_j - 1))
            counter += subtree((i, start_j + 1))
            break

    return counter or 1


if __name__ == "__main__":
    with open(Path(__file__).parent / "data.txt") as f:
        data: list[list[str]] = [list(line) for line in f.read().splitlines()]

    matrix = np.array(data)

    # collection for dynamic programming
    subtrees: dict[tuple[int, int], int] = {}

    start_coords = (0, data[0].index("S"))

    timelines_num = resurse_beam(matrix, start_coords, subtrees)

    print(timelines_num)
