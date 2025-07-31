import sys
input = sys.stdin.readline

Q = []
N = int(input())

for _ in range(N):
    cmd = input().split()

    if cmd[0] == 'push':
        Q.append(int(cmd[1]))

    elif cmd[0] == 'pop':
        if not Q:
            print(-1)
        else:
            print(Q.pop(0))

    elif cmd[0] == 'size':
        print(len(Q))

    elif cmd[0] == 'empty':
        if not Q:
            print(1)
        else:
            print(0)

    elif cmd[0] == 'front':
        if not Q:
            print(-1)
        else:
            print(Q[0])

    elif cmd[0] == 'back':
        if not Q:
            print(-1)
        else:
            print(Q[-1])