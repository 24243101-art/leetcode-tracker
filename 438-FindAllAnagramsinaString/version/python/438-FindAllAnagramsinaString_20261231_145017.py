# Last updated: 12/31/2026, 2:50:17 PM
1
2class Solution:
3    def findAnagrams(self, s: str, p: str) -> list[int]:
4        result = []
5        if len(p) > len(s):
6            return result
7        p_count = [0] * 26
8        s_count = [0] * 26
9        for ch in p:
10            p_count[ord(ch) - ord('a')] += 1
11        for i in range(len(p)):
12            s_count[ord(s[i]) - ord('a')] += 1
13        for i in range(len(s) - len(p) + 1):
14
15            if s_count == p_count:
16                result.append(i)
17
18            if i + len(p) < len(s):
19                s_count[ord(s[i]) - ord('a')] -= 1
20                s_count[ord(s[i + len(p)]) - ord('a')] += 1
21
22        return result
23