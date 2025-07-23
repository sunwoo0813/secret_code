# 최소비용신장트리 Prim 알고리즘
import heapq as hq
def solution(n, costs):
    # 그래프 만들기
    graph = [[] for _ in range(n)]
    for a, b, cost in costs:
        graph[a].append((cost, b))
        graph[b].append((cost, a))
        
    visited = [False] * n # 방문 확인 리스트
    visited[0] = True # 0번 인덱스부터 시작
    Q = graph[0] # 인접행렬
    hq.heapify(Q) # 최소힙으로 만듦
    cnt = 1 # 연결된 섬의 수
    total_cost = 0 # 총 가중치
    
    while Q and cnt < n:
        cost, node = hq.heappop(Q) # 최소 가중치 뺌
        if not visited[node]:
            visited[node] = True
            total_cost += cost
            cnt += 1
            for new_cost, new_node in graph[node]: # 가중치 갱신
                if not visited[new_node]:
                    hq.heappush(Q, (new_cost, new_node))
                    
    return total_cost
