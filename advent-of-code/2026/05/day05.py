
import os
import sys
from collections import defaultdict, deque, Counter
import re
import heapq
import math
import bisect
import numpy as np

cwd = os.getcwd()

with open(f"{cwd}/advent-of-code/2026/05/input.txt") as f:
    buttons = [x[1:-1] for x in f.read().split(' ')]

# Part 1
def push(button, val):
    if '*' in button:
        return val * int(button[1:])
    
    if '/' in button:
        return val // int(button[1:])
    
    if '->' in button:
        a, b = button.split('->')
        return int(str(val).replace(a, b))

    if button == 'oct':
        return int(str(oct(val))[2:])

    if button == 'bksp':
        return int(str(val)[:-1]) if val >= 10 else 0

    return int(str(val) + button)

seen = defaultdict(lambda: math.inf)

def dfs(val, presses):
    if presses > 3 or seen[val] <= presses:
        return
    
    seen[val] = presses

    for button in buttons:
        dfs(push(button, val), presses + 1)


dfs(0, 0)
print(sum(seen.keys()))


# Part 2
res2 = 0
seen2 = set()
q = deque([])
q.append(0)

while q:
    val = q.popleft()
    if val in seen2 or val > 9999:
        continue
    
    seen2.add(val)
    res2 += val
    for button in buttons:
        q.append(push(button, val))

print(res2)

