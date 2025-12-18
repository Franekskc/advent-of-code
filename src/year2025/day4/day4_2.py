from pathlib import Path

import numpy as np


def mark_x(diagram: list[list[str]]):
    pad_len = 1
    data = np.array(diagram)
    data = np.pad(data, pad_len, constant_values=".")
    result_diagram = data.copy()

    processed = 1   # initializing with more than zero
    while processed > 0:
        processed = 0
        for i in range(pad_len, data.shape[0] - pad_len):
            for j in range(pad_len, data.shape[0] - pad_len):
                if data[i, j] == "@":
                    adjacent = data[i - pad_len : i + pad_len + 1, j - pad_len : j + pad_len + 1]
                    paper_rolls = (
                        np.count_nonzero(adjacent == "@") - 1
                    )  # -1 to not count center
                    if paper_rolls < 4:
                        result_diagram[i, j] = "x"
                        processed += 1
        data = result_diagram.copy()
    return result_diagram


if __name__ == "__main__":
    with open(Path(__file__).parent / "data.txt") as f:
        data = [list(line) for line in f.read().splitlines()]

    result_diagram = mark_x(data)

    print(np.count_nonzero(result_diagram == "x"))
