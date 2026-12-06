import math
from collections import defaultdict


class Solution:
    def interchangeableRectangles(self, rectangles: List[List[int]]) -> int:
        ratios = defaultdict(int)

        for rect in rectangles:
            w, h = rect[0], rect[1]
            ratios[w / h] += 1

        res = 0
        for count in ratios.values():
            if count >= 2:
                res += math.comb(count, 2)

        return res
