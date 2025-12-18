from pathlib import Path

import numpy as np


def calculate(matrix: np.ndarray) -> int:
    results = []
    operators = matrix[-1, :]
    numbers = matrix[:-1, :].astype(np.int64)
    for col in range(numbers.shape[1]):
        if operators[col] == "+":
            results.append(np.sum(numbers[:, col]))
        elif operators[col] == "*":
            results.append(np.prod(numbers[:, col]))
        else:
            print(f"Unexpected operator: {operators[col]}")

    return np.sum(results)


if __name__ == "__main__":
    with open(Path(__file__).parent / "data.txt") as f:
        data: list[list[str]] = [line.split() for line in f.read().splitlines()]

    matrix = np.array(data)

    result = calculate(matrix)

    print(result)
