class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        res_map = {}
        stack = []
        n = len(nums)

        for i in range(2 * n):
            i %= n
            while stack and nums[stack[-1]] < nums[i]:
                res_map[stack.pop()] = nums[i]

            stack.append(i)
        
        return [res_map.get(i, -1) for i in range(len(nums))]
