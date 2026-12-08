class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        def _expand_around_center(s, left, right):
        # Expand while both pointers are in bounds and the characters match.
            while left >= 0 and right < n and s[left] == s[right]:
                left -= 1
                right += 1
    
            # The last matching range runs from left + 1 through right - 1.
            return left + 1, right - left - 1
 

        # Track the start and length of the best palindrome found so far.
        best_start = 0
        best_length = 0
 
        for i in range(len(s)):
            # Odd-length palindromes are centered on one character, as in "racecar".
            odd = _expand_around_center(s, i, i)
 
            # Even-length palindromes are centered at a gap, as in "abba".
            even = _expand_around_center(s, i, i + 1)
 
            start, length = odd if odd[1] >= even[1] else even
 
            # A strict comparison keeps the first palindrome when lengths tie.
            if length > best_length:
                best_start = start
                best_length = length
 
        # The end index is exclusive.
        return s[best_start:best_start + best_length]