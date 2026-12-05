class Solution:
    def minimumIndex(self, nums: List[int]) -> int:
        right_counts = Counter(nums)
        left_counts = defaultdict(int)

        for i, num in enumerate(nums):
            left_counts[num] += 1
            right_counts[num] -= 1

            left_len = i + 1
            right_len = len(nums) - i - 1

            if (
                left_counts[num] > left_len // 2
                and right_counts[num] > right_len // 2
            ):
                return i
            
        return -1
