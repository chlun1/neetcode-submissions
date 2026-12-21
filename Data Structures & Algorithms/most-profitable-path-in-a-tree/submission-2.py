from collections import defaultdict, deque


class Solution:
    def mostProfitablePath(self, edges: List[List[int]], bob: int, amount: List[int]) -> int:
        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        q = deque([bob])
        visited = set()
        pre = {}
        t = 0

        while q:
            for _ in range(len(q)):
                u = q.popleft()
                if u == 0:
                    break

                visited.add(u)
    
                for v in adj[u]:
                    if v not in visited:
                        pre[v] = u
                        q.append(v)
    
            t += 1

        u = 0
        path = [u]
        while u != bob:
            u = pre[u]
            path.append(u)

        visited_time = {u: i for i, u in enumerate(path[::-1])}
        q = deque([(0, 0)])
        res = -float("inf")
        visited = set()
        t = 0

        while q:
            for _ in range(len(q)):
                u, score = q.popleft()
    
                if u in visited_time:
                    s = visited_time[u]
                    if s == t:
                        score += amount[u] // 2
                    elif s > t:
                        score += amount[u]
                else:
                    score += amount[u]
    
                visited.add(u)
                is_leaf = True
    
                for v in adj[u]:
                    if v not in visited:
                        is_leaf = False
                        q.append((v, score))
    
                if is_leaf:
                    res = max(res, score)
    
            t += 1

        return res
        