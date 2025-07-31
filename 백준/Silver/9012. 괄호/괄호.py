T = int(input())
for _ in range(T):
    st = input()
    stack = []
    valid = True

    for i in st:
        if i == '(':
            stack.append(i)
        elif i == ')' and not stack:
            valid = False
            break
        elif i == ')' and stack[-1] == '(':
            stack.pop()

    if not stack and valid:
        print('YES')
    else:
        print('NO')