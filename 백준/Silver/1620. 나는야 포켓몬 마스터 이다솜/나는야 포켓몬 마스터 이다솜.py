N, M = map(int, input().split())
dic = {}
lst = []

for i in range(1, N+1):
    name = input()
    dic[name] = i
    lst.append((name, i))

for _ in range(M):
    cmd = input()
    if cmd.isdigit():
        print(lst[int(cmd) - 1][0])
    else:
        print(dic[cmd])