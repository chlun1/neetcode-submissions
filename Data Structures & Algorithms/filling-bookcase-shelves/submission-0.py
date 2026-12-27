class Solution:
    def minHeightShelves(self, books: List[List[int]], shelfWidth: int) -> int:
        n = len(books)
        dp = [float("inf")] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            h = 0
            w = 0

            for j in range(i - 1, -1, -1):
                wj, hj = books[j]
                w += wj

                if w > shelfWidth:
                    break

                h = max(h, hj)
                dp[i] = min(dp[i], dp[j] + h)
                
        return dp[n]
