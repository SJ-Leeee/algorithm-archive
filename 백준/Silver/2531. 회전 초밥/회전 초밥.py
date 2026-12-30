import sys

F, N, K, C = map(int, sys.stdin.readline().split())

chobab = []
for _ in range(F):
    chobab.append(int(sys.stdin.readline()))

answer = -1
chobab += chobab[: K - 1]

answer = 0
for i in range(F):
    s = set(chobab[i : i + K])
    tmp_ans = len(s)
    if C not in s:  # 쿠폰 초밥이 없을 때 +1
        tmp_ans += 1
    answer = max(answer, tmp_ans)


print(answer)