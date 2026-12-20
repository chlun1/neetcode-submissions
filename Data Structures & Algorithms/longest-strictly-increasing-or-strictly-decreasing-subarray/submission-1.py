class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        res = 1
        inc = 1
        dec = 1

        for i in range(1, len(nums)):
            if nums[i] > nums[i - 1]:
                inc += 1
                res = max(res, inc)
            else:
                inc = 1

        for i in range(1, len(nums)):
            if nums[i] < nums[i - 1]:
                dec += 1
                res = max(res, dec)
            else:
                dec = 1

        return res
         