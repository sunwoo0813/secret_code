def solution(participant, completion):
    dic = {}
    total = participant + completion
    for i in total:
        if i in dic:
            dic[i] += 1
        else:
            dic[i] = 1
            
    for i in dic.keys():
        if dic[i] % 2 == 1:
            return i