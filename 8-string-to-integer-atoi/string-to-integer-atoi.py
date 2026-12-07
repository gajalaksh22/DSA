class Solution:
    def myAtoi(self, s: str) -> int:
        i, n = 0, len(s)
        result = 0
 
        # Skip only leading spaces.
        # Checking i < n also handles empty strings and strings of spaces.
        while i < n and s[i] == ' ':
            i += 1
 
        # Read at most one sign. Without a sign, keep the number positive.
        sign = 1
        if i < n and s[i] in ('+', '-'):
            if s[i] == '-':
                sign = -1
            i += 1
 
        # These are the smallest and largest allowed 32-bit values.
        minimum = -(2 ** 31)
        maximum = 2 ** 31 - 1
 
        # Stop at the end or the first character outside '0' to '9'.
        while i < n and '0' <= s[i] <= '9':
            # Subtract the character code of '0' to get the digit's value.
            digit = ord(s[i]) - ord('0')
 
            # Move the existing digits one place left, then add this digit.
            result = result * 10 + digit
            i += 1
 
            # Check after every digit and return a limit immediately.
            # This prevents a long input from building a huge number.
            signed_value = sign * result
            if signed_value >= maximum:
                return maximum
            if signed_value <= minimum:
                return minimum
 
        # Apply the sign. If no digits were read, result is still zero.
        return sign * result