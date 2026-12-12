class Solution:
    
    
    def isPalindrome(self, s: str) -> bool:

        # Keep only letters and digits, convert to lowercase
        s = ''.join(ch.lower() for ch in s if ch.isalnum())

        def helper(i):
            if i >= len(s) // 2:
                return True

            if s[i] != s[len(s) - i - 1]:
                return False

            return helper(i + 1)

        return helper(0)