
import os
import sys
from collections import defaultdict, deque, Counter
import re
import heapq
import math
import bisect
import numpy as np

cwd = os.getcwd()

with open(f"{cwd}/advent-of-code/2026/04/input.txt") as f:
    lines = f.read().splitlines()

# Part 1
res = 0
def determine_moves(barcode):
    if len(uniq := set(barcode)) == 1 or (len(uniq) == 2 and '?' in uniq):
        return 1
    
    m = len(barcode)
    for cand in range(2, m):
        instr = [None] * cand
        fail = False
        for i in range(m):
            if barcode[i] != '?':
                if instr[i % cand] in { None, barcode[i] }:
                    instr[i % cand] = barcode[i]
                else:
                    fail = True
                    break
        if not fail:
            return cand
    
    return len(barcode)

for line in lines:
    res += determine_moves(line)

print(res)

# Part 2
print(determine_moves(''.join(lines)))

