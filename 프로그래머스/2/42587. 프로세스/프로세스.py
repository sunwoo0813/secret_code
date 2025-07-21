from collections import deque

def solution(priorities, location):
    prior = [(idx,i) for idx, i in enumerate(priorities)]
    Q = deque(prior)
    cnt = 1
    
    while Q:
        now = Q.popleft()
        if any(now[1] < q[1] for q in Q):
            Q.append(now)
        else:
            if now[0] == location:
                return cnt
            else:
                cnt += 1
    return cnt