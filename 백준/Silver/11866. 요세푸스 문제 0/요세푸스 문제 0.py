N, K = map(int, input().split())

lst = [i for i in range(1, N+1)]
pos = 0
cnt = 1
answer = []

while len(answer) != N:
    if lst[pos] != 0:
        if cnt == K:
            answer.append(lst[pos])
            lst[pos] = 0
            cnt = 1
            pos += 1
        else:
            cnt += 1
            pos += 1
    else:
        pos += 1

    if pos > len(lst) - 1:
        pos = 0

print('<'+', '.join(map(str, answer))+'>')