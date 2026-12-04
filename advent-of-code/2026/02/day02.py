
import os
import sys
from collections import defaultdict, deque, Counter
import re
import heapq
import math
import bisect
import numpy as np

cwd = os.getcwd()

with open(f"{cwd}/advent-of-code/2026/02/input.txt") as f:
    steps = f.read().strip()

# Part 1
res = 0
order = 'roygbv'
curr = 0
for color in steps:
    nxt = order.index(color)
    diff = (nxt - curr) % 6
    res += 6 if diff == 0 else diff
    curr = nxt

print(res)


# Part 2
res2 = 0
count = Counter(steps)
for color in order:
    res2 += 6 * count[color]
res2 -= 5
for color in order[1:]:
    if color not in count:
        res2 += 1
    else:
        break

print(res2)