# Last updated: 10/12/2026, 7:38:56 PM
1class Solution:
2    def maxSum(self, nums: list[int], k: int) -> int:
3        MOD = 10**9 + 7
4        bit_count = [0] * 32
5
6        for num in nums:
7            for bit in range(32):
8                if num & (1 << bit):
9                    bit_count[bit] += 1
10
11        ans = 0
12
13        for _ in range(k):
14            num = 0
15
16            for bit in range(32):
17                if bit_count[bit] > 0:
18                    num |= (1 << bit)
19                    bit_count[bit] -= 1
20
21            ans = (ans + num * num) % MOD
22
23        return ans