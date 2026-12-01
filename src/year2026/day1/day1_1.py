import math
from collections import Counter
from pathlib import Path

with open(Path(__file__).parent / "data.txt") as f:
# with open(Path(__file__).parent / "example.txt") as f:
    data = f.read().splitlines()


ids_num = Counter(data)

highest = ids_num.most_common(3)

print(highest)
print(math.prod([int(num[0]) for num in highest]))
