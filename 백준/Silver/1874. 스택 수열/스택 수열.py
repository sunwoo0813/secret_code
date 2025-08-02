n = int(input())
lst = [int(input()) for _ in range(n)]

stack = []
result = []
cur = 1
possible = True

for num in lst:
    while cur <= num:
        stack.append(cur)
        result.append('+')
        cur += 1
    if stack[-1] == num:
        stack.pop()
        result.append('-')
    else:
        possible = False
        break

if possible:
    print('\n'.join(result))
else:
    print('NO')