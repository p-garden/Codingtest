from collections import deque
def solution(priorities, location):
    answer = 1
    queue = deque(i for i in range(len(priorities)))
    
    while queue:
        max_i=0
        max_priority=priorities[queue[0]]
        for i in range(len(queue)):
            if max_priority<priorities[queue[i]]:
                max_priority=priorities[queue[i]]
                max_i=i
        for i in range(0,max_i):
            a=queue.popleft()
            queue.append(a)
        exit = queue.popleft()
        if exit == location:
            return answer
        answer+=1
        