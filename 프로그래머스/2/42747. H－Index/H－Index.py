def solution(citations):
    citations.sort(reverse=True)
    answer = 0
    
    for i, c in enumerate(citations, start=1):  

        if c >= i:
            answer = i
        else:
            break
            
    return answer
