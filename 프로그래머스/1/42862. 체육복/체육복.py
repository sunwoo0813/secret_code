def solution(n, lost, reserve):
    lost, reserve = sorted(set(lost) - set(reserve)), sorted(set(reserve) - set(lost))

    
    for r in reserve:
        if r-1 in lost:
            lost.remove(r-1)
        elif r+1 in lost:
            lost.remove(r+1)
                
    return n - len(lost)