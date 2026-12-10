class Solution:
    def maxProduct(self, s: str) -> int:
        res = 0

        def backtrack(i, first, second):
            nonlocal res
            if first == first[::-1] and second == second[::-1]:
                res = max(res, len(first) * len(second))

            if i == len(s):
                return

            backtrack(i + 1, first, second)    

            first.append(s[i])
            backtrack(i + 1, first, second)
            first.pop()

            second.append(s[i])
            backtrack(i + 1, first, second)
            second.pop()

        backtrack(0, [], [])

        return res
