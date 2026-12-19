class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        map2 = {x: i for i, x in enumerate(nums2)}
        res = [-1] * len(nums1)

        for i, num in enumerate(nums1):
            j = map2[num]
            for k in range(j + 1, len(nums2)):
                if nums2[k] > num:
                    res[i] = nums2[k]
                    break

        return res
        