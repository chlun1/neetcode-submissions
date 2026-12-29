class Solution:
    def splitString(self, s: str) -> bool:
        def backtrack(i, prev):
            if i == len(s):
                return True

            num = 0
            for j in range(i, len(s)):
                num = num * 10 + int(s[j])

                if num >= prev:
                    break

                if num == prev - 1:
                    res = backtrack(j + 1, num)
                    if res:
                        return True
                    
            return False

        num = 0
        for i in range(len(s) - 1):
            num = num * 10 + int(s[i])
            if backtrack(i + 1, num):
                return True
            
        return False
