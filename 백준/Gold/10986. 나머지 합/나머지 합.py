import sys

N, M = map(int, sys.stdin.readline().split())
nums = list(map(int, sys.stdin.readline().split()))

cnt = [0] * M
cnt[0] = 1

acc = 0

for num in nums:
    acc = acc + num
    cnt[acc % M] += 1

answer = 0
for k in cnt:
    answer += k * (k - 1) // 2

print(answer)
