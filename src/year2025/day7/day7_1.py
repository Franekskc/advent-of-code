from pathlib import Path

import numpy as np


def draw_beam(matrix: np.ndarray) -> tuple[np.ndarray, int]:
    result_matrix = matrix.copy()
    counter = 0

    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            match matrix[i, j]:
                case "^":
                    if result_matrix[i - 1, j] == "|":
                        counter += 1
                        result_matrix[i, j - 1] = "|"
                        result_matrix[i, j + 1] = "|"
                case ".":
                    if result_matrix[i - 1, j] == "|":
                        result_matrix[i, j] = "|"
                case "S":
                    result_matrix[i + 1, j] = "|"

    return result_matrix, counter


if __name__ == "__main__":
    with open(Path(__file__).parent / "data.txt") as f:
        data: list[list[str]] = [list(line) for line in f.read().splitlines()]

    matrix = np.array(data)

    result_matrix, split_num = draw_beam(matrix)

    print(result_matrix)
    print(split_num)
