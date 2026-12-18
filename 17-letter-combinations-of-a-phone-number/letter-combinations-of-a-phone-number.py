class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        def backtrack(index,digits,current,mapping,answer):
            if index == len(digits):
                answer.append("".join(current))
                return
            letters = mapping[int(digits[index])]
            for letter in letters:
                current.append(letter)
                backtrack(index + 1,digits,current,mapping,answer)
                current.pop()
        answer = []
        current = []
        if not digits:
            return []
        mapping = [
            "","","abc","def","ghi","jkl","mno","pqrs","tuv","wxyz"
        ]
        backtrack(0,digits,current,mapping,answer)
        return answer