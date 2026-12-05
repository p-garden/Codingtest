def solution(sequence, k):
    answer = []
    left = 0
    total =0
    answer_len = len(sequence)+1
    
    for right in range(len(sequence)):
        total += sequence[right]
        while total >= k:
            if total == k:
                if answer_len > (right - left+1):
                    answer= [left,right]
                    answer_len = right - left+1
            total -= sequence[left]
            left+=1
    
            
    return answer