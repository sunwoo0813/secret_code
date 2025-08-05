N = int(input())
time = list(map(int, input().split()))
time.sort(reverse=True)
cnt = 0

for i in range(N):
    cnt += (i+1) * time[i]
    
print(cnt)