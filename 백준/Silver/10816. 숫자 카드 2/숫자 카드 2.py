cards = {}
N = int(input())
for i in map(int, input().split()):
    if i not in cards:
        cards[i] = 1
    else:
        cards[i] += 1

M = int(input())
for j in map(int, input().split()):
    if j in cards:
        print(cards[j], end=' ')
    else:
        print(0, end=' ')