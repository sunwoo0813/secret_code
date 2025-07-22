def solution(answers):
    p1 = [1,2,3,4,5]
    p2 = [2,1,2,3,2,4,2,5]
    p3 = [3,3,1,1,2,2,4,4,5,5]
    
    score = [0,0,0]
    
    for i, num in enumerate(answers):
        if p1[i % len(p1)] == num:
            score[0] += 1
        if p2[i % len(p2)] == num:
            score[1] += 1
        if p3[i % len(p3)] == num:
            score[2] += 1
            
    max_score = max(score)
    
    return [i+1 for i, s in enumerate(score) if s == max_score]