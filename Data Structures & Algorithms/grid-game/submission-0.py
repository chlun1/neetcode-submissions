class Solution:
    def gridGame(self, grid: List[List[int]]) -> int:
        n = len(grid[0])
        prefix = [[grid[0][0]] * n, [grid[1][0]] * n]

        for i in range(1, n):
            prefix[0][i] = prefix[0][i - 1] + grid[0][i]
            prefix[1][i] = prefix[1][i - 1] + grid[1][i]

        res = float("inf")

        for i in range(n):
            # Player 1 moves down at i
            s1 = prefix[0][i] + prefix[1][n - 1] - (prefix[1][i - 1] if i > 0 else 0)

            # Player 2 moves down at 0 or at n - 1
            s2 = max(
                prefix[1][i - 1] if i > 0 else 0,
                prefix[0][n - 1] - prefix[0][i],
            )
            res = min(res, s2) 

        return res
