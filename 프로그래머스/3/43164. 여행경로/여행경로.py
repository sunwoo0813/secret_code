def solution(tickets):
    tickets.sort()
    visited = [False] * len(tickets)
    path = []
    answer = []

    def dfs(current, depth):
        path.append(current)

        if depth == len(tickets):
            answer.append(path[:])
            return True

        for i in range(len(tickets)):
            if not visited[i] and tickets[i][0] == current:
                visited[i] = True
                if dfs(tickets[i][1], depth + 1):
                    return True
                visited[i] = False

        path.pop()
        return False

    dfs("ICN", 0)
    return answer[0]