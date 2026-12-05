def solution(n, computers):
    answer = 0
    parent = [i for i in range(n)]
    def find(a):
        if parent[a] == a:
            return a
        return find(parent[a])
    def union(a,b):
        if find(a) != find(b):
            parent[find(b)] = parent[find(a)]
        
    for i in range(n-1):
        for j in range(i+1,n):
            if computers[i][j] == 1 and find(i) != find(j):
                union(i,j)
                
    computers = set(find(i) for i in parent)
    
    return len(computers)