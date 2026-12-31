# Last updated: 12/31/2026, 3:05:23 PM
1
2class Solution:
3    def countSubstrings(self, s: str) -> int:
4        count = 0
5        for i in range(len(s)):
6            left = i
7            right = i
8            while left >= 0 and right < len(s) and s[left] == s[right]:
9                count += 1
10                left -= 1
11                right += 1
12            left = i
13            right = i + 1
14            while left >= 0 and right < len(s) and s[left] == s[right]:
15                count += 1
16                left -= 1
17                right += 1
18        return count
19