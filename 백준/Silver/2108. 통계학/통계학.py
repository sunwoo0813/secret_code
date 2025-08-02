import sys
from collections import Counter

n = int(sys.stdin.readline())
nums = [int(sys.stdin.readline()) for _ in range(n)]

avg = round(sum(nums) / n)

nums.sort()
median = nums[n // 2]

freq = Counter(nums)
most_common = freq.most_common()
max_freq = most_common[0][1]
candidates = [num for num, count in most_common if count == max_freq]
candidates.sort()
mode = candidates[1] if len(candidates) > 1 else candidates[0]

range_ = nums[-1] - nums[0]

print(avg)
print(median)
print(mode)
print(range_)
