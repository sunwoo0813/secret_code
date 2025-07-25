def solution(n, computers):
    visited = [False] * n
    network = 0
    
    for i in range(n): # 각각의 컴퓨터 모두 검사
        if not visited[i]: # 네트워크 검사 한 적이 없으면
            dfs(i, visited, computers) # 네트워크가 연결된 컴퓨터를 dfs로 탐색하여 서로 연결된 컴퓨터를 모두 확인
            network += 1 # 탐색이 끝나면 하나의 네트워크로 연결되어 있다고 생각
            
    return network
    
def dfs(node, visited, computers):    
    visited[node] = True # 탐색을 시작하는 컴퓨터 방문 처리
    for i, net in enumerate(computers[node]): # node 컴퓨터와 연결되어 있는 컴퓨터 탐색
        if not visited[i] and net == 1: # 방문한 적이 없고 연결되어 있다면
            dfs(i, visited, computers) # 재귀적으로 dfs 탐색. dfs가 끝나면 탐색한 컴퓨터는 vistied 모두 True로 되어있음
