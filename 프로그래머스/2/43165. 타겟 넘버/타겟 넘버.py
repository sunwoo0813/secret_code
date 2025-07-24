from itertools import product

def solution(numbers, target):
    lst = [(i, -i)for i in numbers]
    s = list(map(sum, product(*lst)))
    return s.count(target)