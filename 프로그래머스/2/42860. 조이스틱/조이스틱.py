def solution(name):
    n = len(name)
    total_ud = sum(min(ord(s) - ord('A'), ord('Z') - ord(s) + 1) for s in name)
    
    change_idx = [i for i, c in enumerate(name) if c != 'A']
    if not change_idx:
        return 0

    move = n - 1
    for i in change_idx:
        next_pos = i + 1
        
        while next_pos < n and name[next_pos] == 'A':
            next_pos += 1
            
        move = min(move, 2*i + n - next_pos)
        move = min(move, i + 2*(n - next_pos))

    return total_ud + move