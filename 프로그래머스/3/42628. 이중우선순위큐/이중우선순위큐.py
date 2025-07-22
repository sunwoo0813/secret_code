def solution(operations):
    Q = []
    
    for op in operations:
        cmd, num = op.split()
        
        if cmd == 'I':
            Q.append(int(num))
        else:
            Q.sort()
            if num == '1' and Q:
                Q.pop()
            elif num == '-1' and Q:
                Q.pop(0)
    
    return [0, 0] if not Q else [max(Q), min(Q)]