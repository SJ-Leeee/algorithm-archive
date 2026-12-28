import sys

readline = sys.stdin.readline
t = int(readline())

for _ in range(t):
    # nums = list(map(int, readline().split()))
    H, W, N = map(int, readline().split())
    # 몫이 호수가 되고, 나머지가 층
    floor = N % H  # 나머지
    room = N // H + 1  # 몫

    if floor == 0:
        room -= 1
        floor = H

    answer = floor * 100 + room

    print(answer)
