
import os
import sys
from collections import defaultdict, deque, Counter
import re
import heapq
import math
import bisect
import numpy as np

cwd = os.getcwd()

with open(f"{cwd}/advent-of-code/2026/03/input.txt") as f:
    G = f.read().splitlines()

m, n = len(G), len(G[0])

# Part 1
res = 0
for i in range(m-1):
    for j in range(n-1):
        if G[i][j] == '#':
            diag = 1
            while i + diag < m and j + diag < n:
                res += G[i + diag][j + diag] == '#' and G[i][j + diag] == '#' and G[i + diag][j] == '#'
                diag += 1

print(res)

# Part 2
# count only remaining squares, those not parallel to the grid rows
# intuition: because the square is rotated, we can uniquely identify points relative to their hypothetical square by being leftmost, topmost, etc
res2 = res 
points = []
for i in range(m):
    for j in range(n):
        if G[i][j] == '#':
            points.append((i, j))

points_left = sorted(points, key=lambda x: x[1])
points.sort()
points_lookup = set(points)

def check_complementary_edge(i1, j1, i2, j2):
    '''
    P1(i1, j1) comes from our list of points sorted from left to right (leftmost point, small j)
    P2(i2, j2) comes from our list of points sorted top to bottom (topmost point, small i)
    These two points represent the upper left edge of a rotated square.
    This helper function returns True if there are P3 and P4 to complete the square
    '''
    di = i1 - i2
    dj = j2 - j1
    i3 = i2 + dj
    j3 = j2 + di
    i4 = i3 + di
    j4 = j3 - dj
    return (i3, j3) in points_lookup and (i4, j4) in points_lookup



for i1, j1 in points_left:
    # search for points upper right of p1
    for i2, j2 in points:
        if j2 <= j1:
            continue
        if i2 >= i1:
            break
        res2 += check_complementary_edge(i1, j1, i2, j2)

print(res2)
    




