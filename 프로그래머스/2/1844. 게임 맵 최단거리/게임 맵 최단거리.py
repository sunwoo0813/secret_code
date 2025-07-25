import heapq as hq

def solution(maps):
    n, m = len(maps), len(maps[0]) # 도착지점 x,y 좌표
    visited = [[False] * m for _ in range(n)] # 방문을 표시할 리스트
    Q = [(0, 0, 0)] # 첫 시작점
    visited[0][0] = True

    while Q:
        dist, x, y = hq.heappop(Q)
        if (x, y) == (n - 1, m - 1): # 시작점이 도착점이면 끝
            return dist + 1
        
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]: # 상하좌우 갈 수 있는 곳 확인
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < m and maps[nx][ny] == 1: # 갈수 있는 곳이 maps 안에 있다면
                if not visited[nx][ny]: # 간 적이 없다면
                    visited[nx][ny] = True # 갈거라고 미리 표시. 중복을 방지하기 위함
                    hq.heappush(Q, (dist + 1, nx, ny)) # dist+1 하는 이유가 그 점까지 가는 거리임. 어차피 다른데로 돌아가도 최소힙이니까 결국 제일 짧은 곳으로 감
    return -1
