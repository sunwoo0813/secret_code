import sys

def custom_round(n):
    return int(n + 0.5)

n = int(sys.stdin.readline())
if n == 0:
    print(0)
else:
    scores = [int(sys.stdin.readline()) for _ in range(n)]
    scores.sort()
    cut = custom_round(n * 0.15)
    trimmed = scores[cut:n - cut]
    avg = custom_round(sum(trimmed) / len(trimmed))
    print(avg)

