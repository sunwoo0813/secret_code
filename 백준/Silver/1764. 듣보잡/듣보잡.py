import sys
input = sys.stdin.readline

N, M = map(int, input().split())
listen = {input().strip() for _ in range(N)}
see = {input().strip() for _ in range(M)}

common = sorted(listen & see)
print(len(common))
print("\n".join(common))