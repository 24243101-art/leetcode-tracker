# Last updated: 12/31/2026, 2:50:53 PM
1class Solution:
2    def minLength(self, s: str) -> int:
3        stack = []
4
5        for char in s:
6            stack.append(char)
7
8            if len(stack) >= 2:
9                if stack[-2] == 'A' and stack[-1] == 'B':
10                    stack.pop()
11                    stack.pop()
12
13                elif stack[-2] == 'C' and stack[-1] == 'D':
14                    stack.pop()
15                    stack.pop()
16
17        return len(stack)   