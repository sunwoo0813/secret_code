import heapq as hq

def solution(maps):
    n, m = len(maps), len(maps[0])
    visited = [[False] * m for _ in range(n)]
    Q = [(0, 0, 0)]
    visited[0][0] = True

    while Q:
        dist, x, y = hq.heappop(Q)
        if (x, y) == (n - 1, m - 1):
            return dist + 1
        
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < m and maps[nx][ny] == 1:
                if not visited[nx][ny]:
                    visited[nx][ny] = True
                    hq.heappush(Q, (dist + 1, nx, ny))
    return -1