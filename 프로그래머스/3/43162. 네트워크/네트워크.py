def solution(n, computers):
    visited = [False] * n
    network = 0
    
    for i in range(n):
        if not visited[i]:
            dfs(i, visited, computers)
            network += 1
            
    return network
    
def dfs(node, visited, computers):    
    visited[node] = True
    for i, net in enumerate(computers[node]):
        if not visited[i] and net == 1:
            dfs(i, visited, computers)