from pathlib import Path

import numpy as np


def calculate(matrix: np.ndarray) -> int:
    results = []

    matrix = np.append(
        matrix, np.array([[" "] for _ in range(matrix.shape[0])]), axis=1
    )
    operators = matrix[-1, :]
    numbers = matrix[:-1, :]

    def non_empty(arr):
        return arr[arr != " "]

    equation_nums = []
    op = ""
    for col in range(numbers.shape[1]):
        op = operators[col] if operators[col] != " " else op
        num = "".join(non_empty(numbers[:, col]))

        if num != "":
            equation_nums.append(int(num))
        else:
            if op == "+":
                results.append(np.sum(equation_nums))
            elif op == "*":
                results.append(np.prod(equation_nums))
            equation_nums = []

    return np.sum(results)


if __name__ == "__main__":
    with open(Path(__file__).parent / "data.txt") as f:
        data: list[list[str]] = [list(line) for line in f.read().splitlines()]

    matrix = np.array(data)

    result = calculate(matrix)

    print(result)
