import sys

readline = sys.stdin.readline
ex = str(readline().strip())
n = len(ex)
min_ans = 10**6


def solve(exam):
    n = len(exam)
    dp = [[-1] * n for _ in range(n)]
    for i in range(n):
        dp[i][i] = 0

    def dfs(s, l):
        # 넘어가선 안되고
        if s >= l:
            return 0

        # 이미값이 있다면 리턴
        if dp[s][l] != -1:
            return dp[s][l]

        if exam[s] == exam[l]:
            dp[s][l] = dfs(s + 1, l - 1)
        else:
            dp[s][l] = 1 + min(dfs(s + 1, l - 1), dfs(s, l - 1), dfs(s + 1, l))

        return dp[s][l]

    return dfs(0, n - 1)


min_ans = solve(ex)

for i in range(n):
    for j in range(i + 1, n):
        if ex[i] == ex[j]:
            continue
        t = ex[:i] + ex[j] + ex[i + 1 : j] + ex[i] + ex[j + 1 :]
        min_ans = min(min_ans, solve(t) + 1)


print(min_ans)
