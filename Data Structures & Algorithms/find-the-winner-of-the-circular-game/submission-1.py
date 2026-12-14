class Solution:
    def findTheWinner(self, n: int, k: int) -> int:
        res = 0

        for size in range(1, n + 1):
            res = (res + k) % size

        return res + 1
