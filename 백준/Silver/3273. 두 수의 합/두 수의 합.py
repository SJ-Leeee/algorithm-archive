import sys

N = int(sys.stdin.readline())
arr = list(map(int, sys.stdin.readline().split()))
X = int(sys.stdin.readline())


arr.sort()
i = 0
j = len(arr) - 1
answer = 0
while True:
    if i >= j:
        break

    if arr[i] + arr[j] > X:
        j -= 1
    elif arr[i] + arr[j] < X:
        i += 1
    else:
        answer += 1
        i += 1

print(answer)