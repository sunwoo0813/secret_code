from collections import deque
# BFS로 풀었음. 큐에 바꿀 수 있는 단어와 현재 단어를 비교하여 바꿀 수 있다면 카운트 +1 해서 큐에 다시 넣는다. 방문표시를 해서 중복을 방지.
def solution(begin, target, words):
    Q = deque([(0, begin)]) # 첫시작. 카운트는 0
    visited = [False] * len(words) # 방문을 표시하는 리스트
    
    while Q: # 큐가 빌때까지 돌림
        cnt, start = Q.popleft() # 선입선출
        if start == target: # 타겟이랑 같으면 종료
            return cnt
        for idx, word in enumerate(words):
            if not visited[idx] and change(start, word): # 방문한 적 없고, 바꿀 수 있으면
                visited[idx] = True # 방문 표시
                Q.append((cnt+1, word)) # 카운트 +1 하고 삽입
    return 0

def change(start, word): # 바꿀 수 있는지 확인하는 함수
    cnt = 0
    for idx, s in enumerate(start):
        if s == word[idx]:
            cnt += 1
    return True if cnt == len(word)-1 else False
