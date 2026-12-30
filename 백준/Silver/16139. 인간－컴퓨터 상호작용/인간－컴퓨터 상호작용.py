from bisect import bisect_left, bisect_right
from string import ascii_lowercase
import sys

d = {c: [] for c in ascii_lowercase}

S = sys.stdin.readline().strip()
T = int(sys.stdin.readline().strip())
for idx, c in enumerate(S):
    d[c].append(idx)


for _ in range(T):
    c, a, b = sys.stdin.readline().split()
    a, b = int(a), int(b)
    print(bisect_right(d[c], b) - bisect_left(d[c], a))
    # bisect_right 초과되는 첫 위치
    # bisect_left 이상인 첫 위치
# a 0 5
