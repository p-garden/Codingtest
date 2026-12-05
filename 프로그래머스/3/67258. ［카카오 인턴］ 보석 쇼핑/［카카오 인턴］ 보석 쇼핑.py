def solution(gems):
    
    gems_type = set(gems)
    answer = [1,len(gems)]
    left = 0
    kinds=0
    answer_len = len(gems) + 1
    gems_cnt = {gem: 0 for gem in gems_type}
    for right in range(len(gems)):
        if gems_cnt[gems[right]] ==0:
            kinds += 1
        gems_cnt[gems[right]] +=1
        
        while kinds == len(gems_type):
            current_len = right-left+1
            if current_len < answer_len:
                answer_len = current_len
                answer = [left + 1, right + 1]
                
            gems_cnt[gems[left]] -= 1
            if gems_cnt[gems[left]] ==0:
                kinds -= 1
            left +=1
        
        
    return answer