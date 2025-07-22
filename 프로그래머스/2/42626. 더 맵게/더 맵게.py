import heapq

def solution(scoville, K):
    heapq.heapify(scoville)
    cnt = 0
    
    while len(scoville) > 1 and scoville[0] < K:
        one = heapq.heappop(scoville)
        two = heapq.heappop(scoville)
        heapq.heappush(scoville, one+(two*2))
        cnt += 1

    return cnt if scoville[0] >= K else -1