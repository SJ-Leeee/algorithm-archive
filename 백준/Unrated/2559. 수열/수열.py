import sys

S, T = map(int, sys.stdin.readline().split())

n_list = list(map(int, sys.stdin.readline().split()))

# 10 2
cur_sum = sum(n_list[:T])  # 이건 0과 1을 더한것
best_sum = cur_sum
for i in range(T, S):
    cur_sum = cur_sum - n_list[i - T] + n_list[i]

    if cur_sum > best_sum:
        best_sum = cur_sum

print(best_sum)
