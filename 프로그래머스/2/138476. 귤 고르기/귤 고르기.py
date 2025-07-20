def solution(k, tangerine):
    count_dict = {}
    
    for t in tangerine:
        if t in count_dict:
            count_dict[t] += 1
        else:
            count_dict[t] = 1

    freq = sorted(count_dict.values(), reverse=True)

    answer = 0
    total = 0
    for f in freq:
        total += f
        answer += 1
        if total >= k:
            break

    return answer
