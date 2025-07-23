def solution(n, wires):
    # 그래프 만들기
    graph = [[] for _ in range(n+1)] # 문제에서 0번 전봇대는 없기 때문에 비워둠
    for i, j in wires:
        graph[i].append(j)
        graph[j].append(i)
        
    answer = n        
    for a, b in wires:
        visited = [False] * (n+1) # 0인덱스 비워둠. 간선을 자를때마다 새로 갱신
        visited[b] = True # a를 기준으로 탐색할거기 때문에 b로는 못감
        count = dfs(a, graph, visited)
        answer = min(answer, abs(count - (n-count))) # 최솟값 최신화
        
    return answer
        
def dfs(node, graph, visited):
    visited[node] = True
    cnt = 1
    for link in graph[node]:
        if not visited[link]:
            cnt += dfs(link, graph, visited) # 재귀적으로 깊이기반탐색
    return cnt
