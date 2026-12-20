class Solution:
    def findMaximumXOR(self, nums: List[int]) -> int:
        mask = 0
        res = 0

        for b in range(max(nums).bit_length(), -1, -1):
            mask |= (1 << b)
            prefixes = {num & mask for num in nums}
            candidate = res | (1 << b)
            
            if any((candidate ^ p) in prefixes for p in prefixes):
                res = candidate

        return res
