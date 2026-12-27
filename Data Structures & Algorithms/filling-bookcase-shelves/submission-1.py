import sys


class Solution:
    def minHeightShelves(self, books: List[List[int]], shelfWidth: int) -> int:
        n = len(books)
        sys.setrecursionlimit(max(2000, n + 50))
        cache = {}

        def dfs(i):
            if i == 0:
                return 0

            if i in cache:
                return cache[i]

            res = float("inf")
            h = 0
            w = 0

            for j in range(i - 1, -1, -1):
                wj, hj = books[j]
                w += wj

                if w > shelfWidth:
                    break

                h = max(h, hj)
                res = min(res, dfs(j) + h)

            cache[i] = res
            return res

        return dfs(n)   
