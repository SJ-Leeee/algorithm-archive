import sys

C, T = map(int, sys.stdin.readline().split())
numbers = list(map(int, sys.stdin.readline().split()))
number_cum = [0] * len(numbers)
a = 0
for i, num in enumerate(numbers):
    a += num
    number_cum[i] = a


for _ in range(T):
    i, j = map(int, sys.stdin.readline().split())
    big = number_cum[j - 1]
    small = 0 if i == 1 else number_cum[i - 2]

    print(big - small)
