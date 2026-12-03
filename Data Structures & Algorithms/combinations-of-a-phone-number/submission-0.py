class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        digitToChar = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz",
        }

        if digits:
            res.append("")

        for digit in digits:
            tmp = []
            for char in digitToChar[digit]:
                for combo in res:
                    tmp.append(combo + char)
            res = tmp

        return res