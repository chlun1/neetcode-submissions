from collections import deque


class Solution:
    def findTheWinner(self, n: int, k: int) -> int:
        q = deque(list(range(1, n + 1)))

        while len(q) > 1:
            for _ in range(k - 1):
                player = q.popleft()
                q.append(player)

            q.popleft()

        return q[0]
