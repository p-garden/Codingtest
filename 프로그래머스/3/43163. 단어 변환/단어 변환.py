from collections import deque
def solution(begin, target, words):
    answer = 0
    def check(word1,word2):
        cnt=0
        for i in range(len(word1)):
            if word1[i] == word2[i]:
                cnt+=1
        if cnt == len(word1)-1:
            return True
        else:
            return False
        
    queue = deque()
    queue.append((begin,0))
    while queue:
        start,dist = queue.popleft()
        if start == target:
            return dist
        for word in words:
            if check(start,word):
                words.remove(word)
                queue.append((word,dist+1))
    return 0