from collections import defaultdict, deque


class Solution:
    def numOfMinutes(self, n: int, headID: int, manager: List[int], informTime: List[int]) -> int:
        adj = defaultdict(list)
        for u, v in enumerate(manager):
            if v != -1:
                adj[v].append(u)

        q = deque([(headID, 0)])
        res = 0

        while q:
            for _ in range(len(q)):
                employee, t = q.popleft()
                res = max(res, t)
                inform_time = informTime[employee]

                for u in adj[employee]:
                    q.append((u, t + inform_time))

        return res
