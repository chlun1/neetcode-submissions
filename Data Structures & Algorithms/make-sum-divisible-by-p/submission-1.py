class Solution:
    def minSubarray(self, nums: List[int], p: int) -> int:
        total = sum(nums)
        if total < p:
            return -1

        r_tot = total % p

        if r_tot == 0:
            return 0

        curr_sum = 0
        prefix = {0: -1}
        res = len(nums)

        for i, num in enumerate(nums):
            curr_sum += num
            r = curr_sum % p
            needed = (p + (r - r_tot)) % p

            if needed in prefix:
                res = min(res, i - prefix[needed])

            prefix[r] = i

        return res if res < len(nums) else -1
        