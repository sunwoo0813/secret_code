N = int(input())
cnt = 0

while N > 0:
    if N < 3:
        cnt = -1
        break
    elif N >= 5:
        if N % 5 == 0:
            cnt += N // 5
            break
        elif N % 3 == 0 and N < 15:
            cnt += N // 3
            break
        cnt += 1
        N -= 5
    else:
        cnt += 1
        N -= 3
print(cnt)