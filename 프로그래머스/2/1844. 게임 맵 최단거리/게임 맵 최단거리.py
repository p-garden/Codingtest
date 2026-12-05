from collections import deque
def solution(maps):
    answer = 0
    queue = deque()
    dx = [0,0,1,-1]
    dy = [1,-1,0,0]
    
    maps[0][0] = 0
    queue.append((0,0,1))
    
    while queue:
        x,y,dist = queue.popleft()
        if x == len(maps)-1 and y ==len(maps[0])-1:
            return dist
        for i in range(4):
            nx = x+dx[i]
            ny = y+dy[i]
            if (0<=nx<len(maps) and (0<=ny<len(maps[0])) and maps[nx][ny] ==1):
                maps[nx][ny] =0
                queue.append((nx,ny,dist+1))
                
    
    return -1