from collections import defaultdict


class Solution:
    def mostVisitedPattern(self, username: List[str], timestamp: List[int], website: List[str]) -> List[str]:
        user_history = defaultdict(list)
        for user, ts, site in zip(username, timestamp, website):
            user_history[user].append((site, ts))

        for k in user_history.keys():
            user_history[k].sort(key=lambda x: x[1])
        
        scores = defaultdict(int)

        def backtrack(start, curr, hist):
            if len(curr) == 3:
                key = ",".join(curr)
                if key not in visited:
                    scores[key] += 1
                    visited.add(key)
                return

            for i in range(start, len(hist)):
                curr.append(hist[i])
                backtrack(i + 1, curr, hist)
                curr.pop()

        for history in user_history.values():
            visited = set()
            hist = [x[0] for x in history]
            backtrack(0, [], hist)
        
        res = list(scores.items())
        res.sort(key=lambda x: (-x[1], x[0]))

        return res[0][0].split(",")