def solution(name):
    n = len(name) # 이름 길이
    total_ud = sum(min(ord(s) - ord('A'), ord('Z') - ord(s) + 1) for s in name) # 업다운은 아스키코드로 더함
    
    change_idx = [i for i, c in enumerate(name) if c != 'A'] # 바꿔야하는 알파벳의 인덱스를 모아둔 리스트
    if not change_idx: # 바꿔야될게 없을때 예외처리
        return 0

    move = n - 1 # 오른쪽으로만 간다고 가정
    for i in change_idx: # i는 돌아갈 지점
        next_pos = i + 1
        
        while next_pos < n and name[next_pos] == 'A': # 오른쪽으로 가면서 'A'가 아닌 알파벳의 인덱스를 찾음
            next_pos += 1
            
        # 최솟값을 계속 갱신
        move = min(move, 2*i + n - next_pos) # i까지 갔을때 왼쪽으로 돌아가서 처리할까
        move = min(move, i + 2*(n - next_pos)) # 왼쪽을 먼저 처리하고 돌아올

    return total_ud + move
