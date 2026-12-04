from collections import defaultdict


class Solution:
    def leastBricks(self, wall: List[List[int]]) -> int:
        widths = defaultdict(int)

        for row in wall:
            prefix = [0] * (len(row) + 1)

            for i in range(len(row) - 1):
                prefix[i + 1] = prefix[i] + row[i]
                widths[prefix[i + 1]] += 1

        return len(wall) - max(widths.values()) if len(widths) > 0 else len(wall)
