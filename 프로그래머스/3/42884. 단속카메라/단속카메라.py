def solution(routes):
    routes.sort(key= lambda x: x[1])
    pos = routes[0][1]
    answer = 1
    for In, Out in routes[1:]:
        if pos < In:
            answer += 1
            pos = Out
    return answer