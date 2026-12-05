def solution(numbers, target):
    answer = 0
    def dfs(cur,cnt):
        if cnt ==len(numbers):
            if cur == target:
                return 1
            else:
                return 0
        plus = dfs(cur+numbers[cnt], cnt+1)
        minus = dfs(cur-numbers[cnt], cnt+1)
        return plus+minus      
        
           
    return dfs(0,0)