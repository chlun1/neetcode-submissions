class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        res = 0

        for i in range(len(nums)):
            length = 1
            for j in range(i + 1, len(nums)):
                if nums[j] <= nums[j - 1]:
                    break
                length += 1

            res = max(res, length)

        for i in range(len(nums)):
            length = 1
            for j in range(i + 1, len(nums)):
                if nums[j] >= nums[j - 1]:
                    break
                length += 1

            res = max(res, length)

        return res
