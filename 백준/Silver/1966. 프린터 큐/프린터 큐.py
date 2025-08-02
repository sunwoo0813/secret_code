n = int(input())
for _ in range(n):
    N, M = map(int, input().split())
    lst = map(int, input().split())
    new_lst = [(idx, i) for idx, i in enumerate(lst)]
    cnt = 1

    while new_lst:
        now = new_lst.pop(0)
        if any(now[1] < q[1] for q in new_lst):
            new_lst.append(now)
        else:
            if now[0] == M:
                print(cnt)
                break
            else:
                cnt += 1