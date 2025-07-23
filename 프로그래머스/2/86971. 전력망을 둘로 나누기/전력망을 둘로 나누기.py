def solution(n, wires):
    # 그래프 만들기
    graph = [[] for _ in range(n+1)]
    for i, j in wires:
        graph[i].append(j)
        graph[j].append(i)
        
    answer = n        
    for a, b in wires:
        visited = [False] * (n+1)
        visited[b] = True
        count = dfs(a, graph, visited)
        answer = min(answer, abs(count - (n-count)))
        
    return answer
        
def dfs(node, graph, visited):
    visited[node] = True
    cnt = 1
    for link in graph[node]:
        if not visited[link]:
            cnt += dfs(link, graph, visited)
    return cnt