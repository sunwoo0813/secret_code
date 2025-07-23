import heapq as hq

def solution(n, costs):
    graph = [[] for _ in range(n)]
    for a, b, cost in costs:
        graph[a].append((cost, b))
        graph[b].append((cost, a))
        
    visited = [False] * n
    visited[0] = True
    Q = graph[0]
    hq.heapify(Q)
    cnt = 1
    total_cost = 0
    
    while Q and cnt < n:
        cost, node = hq.heappop(Q)
        if not visited[node]:
            visited[node] = True
            total_cost += cost
            cnt += 1
            for new_cost, new_node in graph[node]:
                if not visited[new_node]:
                    hq.heappush(Q, (new_cost, new_node))
                    
    return total_cost