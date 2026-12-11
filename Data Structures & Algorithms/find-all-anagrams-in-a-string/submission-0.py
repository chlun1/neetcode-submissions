from collections import Counter


class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        p_cnts = Counter(p)
        res = []
        required = len(p_cnts)
        
        l = 0
        for r in range(len(s)):
            c = s[r]
            if c in p_cnts:
                p_cnts[c] -= 1
                if p_cnts[c] == 0:
                    required -= 1
            
            if r - l + 1 > len(p):
                if s[l] in p_cnts:
                    p_cnts[s[l]] += 1
                    if p_cnts[s[l]] == 1:
                        required += 1
                l += 1

            if required == 0:
                res.append(l)

        return res
