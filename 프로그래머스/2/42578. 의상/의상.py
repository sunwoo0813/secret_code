def solution(clothes):
    answer = 1
    closet = {}
    for i, j in clothes:
        if j in closet:
            closet[j] += 1
        else:
            closet[j] = 1
            
    for count in closet.values():
        answer *= count+1
        
    return answer-1