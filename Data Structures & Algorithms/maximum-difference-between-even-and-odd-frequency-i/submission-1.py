class Solution:
    def maxDifference(self, s: str) -> int:
        counts = [0] * 26
        for c in s:
            counts[ord(c) - ord("a")] += 1

        max_odd = 0
        min_even = len(s)

        for count in counts:
            if count == 0:
                continue
            if count % 2 == 0:
                min_even = min(min_even, count)
            else:
                max_odd = max(max_odd, count)

        return max_odd - min_even
                