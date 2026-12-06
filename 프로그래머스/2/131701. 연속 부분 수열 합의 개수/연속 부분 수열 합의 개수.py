def solution(elements):
    local_sum = set()
    n = len(elements)
    
    for length in range(1,n+1):
        total = sum(elements[:length])
        local_sum.add(total)
        
        for start in range(1,n):
            total -= elements[start-1]
            total += elements[(length+start-1) % n]
            local_sum.add(total)
            
    
    return len(local_sum)