from itertools import permutations

def solution(k, dungeons):
    max_cnt = 0
    for dungeon_list in permutations(dungeons):
        cnt = 0
        current_k = k
        for dungeon in dungeon_list:
            if current_k >= dungeon[0]:
                current_k -= dungeon[1]
                cnt += 1
            else:
                break
        max_cnt = max(max_cnt, cnt)
    return max_cnt