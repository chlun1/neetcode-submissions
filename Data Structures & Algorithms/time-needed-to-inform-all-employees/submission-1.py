import heapq
from collections import defaultdict


class Solution:
    def numOfMinutes(self, n: int, headID: int, manager: List[int], informTime: List[int]) -> int:
        adj = defaultdict(list)
        for u, v in enumerate(manager):
            if v != -1:
                adj[v].append(u)

        min_heap = [(0, headID)]
        heapq.heapify(min_heap)

        t = 0

        while min_heap:
            t, employee = heapq.heappop(min_heap)
            inform_time = informTime[employee]

            for u in adj[employee]:
                heapq.heappush(min_heap, (t + inform_time, u))

        return t
