class Solution:
    def missingRolls(self, rolls: List[int], mean: int, n: int) -> List[int]:
        num_rolls = len(rolls) + n
        total = mean * num_rolls
        curr_total = sum(rolls)

        res = []
        remaining = total - curr_total

        for i in range(n, 0, -1):
            if remaining <= 0:
                break

            added = max(1, min(6, remaining - i + 1))
            res.append(added)
            remaining -= added

        return res if len(res) == n and remaining == 0 else []
