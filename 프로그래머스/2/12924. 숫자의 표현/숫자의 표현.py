def solution(n):
    answer = 0
    
    num = [i for i in range(1,n+1)]

    for start in range(1,n+1):
        local_sum=0
        for end in range(start, n+1):
            local_sum += end
            if local_sum == n:
                answer+=1
                break
            if local_sum > n:
                break
    return answer