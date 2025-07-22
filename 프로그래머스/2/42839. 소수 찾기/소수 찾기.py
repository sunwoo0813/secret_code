from itertools import permutations

def solution(numbers):
    num_list = list(numbers)
    pr_list = set()
    cnt = 0
    for i in range(1,len(numbers)+1):
        for pr in permutations(num_list, i):
            pr_list.add(int(''.join(pr)))
    
    for n in pr_list:
        if is_prime(n):
            cnt += 1
    
    return cnt
    
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True