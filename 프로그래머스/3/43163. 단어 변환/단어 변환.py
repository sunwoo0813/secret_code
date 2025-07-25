from collections import deque
def solution(begin, target, words):
    Q = deque([(0, begin)])
    visited = [False] * len(words)
    
    while Q:
        cnt, start = Q.popleft()
        if start == target:
            return cnt
        for idx, word in enumerate(words):
            if not visited[idx] and change(start, word):
                visited[idx] = True
                Q.append((cnt+1, word))
    return 0

def change(start, word):
    cnt = 0
    for idx, s in enumerate(start):
        if s == word[idx]:
            cnt += 1
    return True if cnt == len(word)-1 else False