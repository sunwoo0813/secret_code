from collections import deque

def solution(prices):
    answer = []
    prices = deque(prices)
    
    while prices:
        time = 0
        p = prices.popleft()
        
        for i in prices:
            if p <= i:
                time += 1
            else:
                time += 1
                break
                
        answer.append(time)
        
    return answer