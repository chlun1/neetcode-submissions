class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        res = 0
        l = 0
        tot = 0
        threshold *= k

        for r in range(len(arr)):
            tot += arr[r]

            if r - l + 1 > k:
                tot -= arr[l]
                l += 1

            if r - l + 1 == k and tot >= threshold:
                res += 1

        return res
