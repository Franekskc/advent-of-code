from collections import defaultdict
from re import finditer
import math

with open("data.txt", "r+") as file:
    data = file.read().splitlines()

parts = defaultdict(list)
symbols = {(r, c) for r in range(140)
           for c in range(140)
           if data[r][c] == '*'}

for r, row in enumerate(data):
    for m in finditer(r'\d+', row):
        adj = {(r + s, c + d) for s in (-1, 0, 1)
               for d in (-1, 0, 1)
               for c in range(*m.span())}
        for c in adj & symbols:
            parts[c].append(int(m[0]))

print(sum(math.prod(p) for p in parts.values() if len(p) == 2))
