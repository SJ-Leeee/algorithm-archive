def solution(numbers):
    answer = [-1] * len(numbers)
    stack = []
    for idx, i in enumerate(numbers):
    # 만약 스택이 있고, 스택에 있는게 더작다면 빼고 인덱스에 체크
        while stack and stack[-1][1] < i:
            a, b = stack.pop()
            answer[a] = i

        stack.append((idx, i))

    while stack:
        a, b = stack.pop()
        answer[a] = -1
    return answer
