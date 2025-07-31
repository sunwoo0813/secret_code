while True:
    N = input()
    if N == '.':
        break

    stack = []
    valid = True

    for i in N:
        if i == '(' or i == '[':
            stack.append(i)
        elif i == ')':
            if not stack or stack[-1] != '(':
                valid = False
                break
            stack.pop()
        elif i == ']':
            if not stack or stack[-1] != '[':
                valid = False
                break
            stack.pop()

    if valid and not stack:
        print('yes')
    else:
        print('no')