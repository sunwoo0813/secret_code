from collections import deque

def solution(progresses, speeds):
    answer = []
    queue = deque([(100-p-1)//s + 1 for p, s in zip(progresses,speeds)])
    
    while queue:
        days = queue.popleft()
        cnt = 1
        
        while queue and queue[0] <= days:
            cnt += 1
            queue.popleft()
            
        answer.append(cnt)
        
    return answer