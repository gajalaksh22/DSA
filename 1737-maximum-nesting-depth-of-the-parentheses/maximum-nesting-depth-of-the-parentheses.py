class Solution:
    def maxDepth(self, s: str) -> int:
        depth = 0
        deepest = 0
        for ch in s:
            if ch == '(':
                depth += 1
                deepest = max(depth,deepest)
            elif ch == ')':
                depth -= 1
        return deepest
