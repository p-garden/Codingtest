def solution(arr):
    answer = []
    answer.append(arr[0])
    for a in arr:
        if answer and answer[-1] != a:
            answer.append(a)
    return answer