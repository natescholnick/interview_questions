
import os
import sys
from collections import defaultdict, deque, Counter
import re
import heapq
import math
import bisect
import numpy as np

cwd = os.getcwd()

with open(f"{cwd}/advent-of-code/2026/01/input.txt") as f:
    lines = f.read().splitlines()

# Part 1
res = 1
counts = Counter(int(x) for x in lines)
nums = list(counts.keys())
nums.sort(key=lambda x: -counts[x])

for i in range(3):
    res *= nums[i]

print(res)

# Part 2
res2 = 1
for i in range(3):
    res2 *= nums[-i-1]

print(res2)
