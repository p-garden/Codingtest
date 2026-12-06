def solution(elements):
    n = len(elements)
    local_sum = set()
    
    for i in range(1,n+1):
        total = sum(elements[:i])
        local_sum.add(total)
        
        for j in range(1,n):
            total += elements[(i+j-1) % n]
            total -= elements[j-1]
            local_sum.add(total)
    return len(local_sum)