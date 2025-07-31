ISBN = input()
check = 0
answer = int(ISBN[-1])

for i in range(12):
    if ISBN[i] == '*':
        check = i
    else:
        if i % 2 == 0:
            answer += int(ISBN[i])
        else:
            answer += int(ISBN[i]) * 3

if check % 2 == 0:
    for x in range(10):
        temp = answer + x
        if temp % 10 == 0:
            print(x)
            break
else:
    for x in range(10):
        temp = answer + x * 3
        if temp % 10 == 0:
            print(x)
            break