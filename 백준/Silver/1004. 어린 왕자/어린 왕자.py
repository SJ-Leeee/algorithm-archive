import math
import sys

input = sys.stdin.readline

T = int(input().strip())

for _ in range(T):
    x1, y1, x2, y2 = map(int, input().split())
    n = int(input().strip())
    circles = [tuple(map(int, input().split())) for _ in range(n)]
    answer = 0
    for circle in circles:
        x, y, r = circle
        # start_in_circle = math.sqrt((x1 - x) ** 2 + (y1 - y) ** 2)
        # goal_in_circle = math.sqrt((x2 - x) ** 2 + (y2 - y) ** 2)

        # if not (start_in_circle > r and goal_in_circle > r) or (
        #     start_in_circle < r and goal_in_circle < r
        # ):
        #     answer += 1
        d1_sq = (x1 - x) ** 2 + (y1 - y) ** 2
        d2_sq = (x2 - x) ** 2 + (y2 - y) ** 2
        r_sq = r**2

        in1 = d1_sq < r_sq
        in2 = d2_sq < r_sq

        if in1 != in2:
            answer += 1
    print(answer)