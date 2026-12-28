# Last updated: 12/28/2026, 7:18:53 PM
1
2class Solution:
3    def checkEqualPartitions(self, nums: List[int], target: int) -> bool:
4        total = 1
5        for n in nums:
6            total *= n
7        if total != target * target:
8            return False
9        def check(i, product, count):
10            if product == target:
11                return count > 0 and count < len(nums)
12            if i == len(nums) or product > target:
13                return False
14            if check(i + 1, product * nums[i], count + 1):
15                return True
16            return check(i + 1, product, count)
17
18        return check(0, 1, 0)
19