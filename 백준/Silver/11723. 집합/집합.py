import sys
input = sys.stdin.readline
write = sys.stdout.write

M = int(input())
bitmask = 0

for _ in range(M):
    cmd = input().split()

    if cmd[0] == 'add':
        bitmask |= (1 << int(cmd[1]))

    elif cmd[0] == 'remove':
        bitmask &= ~(1 << int(cmd[1]))

    elif cmd[0] == 'check':
        write('1\n' if bitmask & (1 << int(cmd[1])) else '0\n')

    elif cmd[0] == 'toggle':
        bitmask ^= (1 << int(cmd[1]))

    elif cmd[0] == 'all':
        bitmask = (1 << 21) - 1  # 1~20 비트 켜기

    elif cmd[0] == 'empty':
        bitmask = 0