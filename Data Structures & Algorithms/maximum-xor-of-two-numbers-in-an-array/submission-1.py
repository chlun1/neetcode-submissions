class TrieNode:
    def __init__(self):
        self.children = {}


class Solution:
    def findMaximumXOR(self, nums: List[int]) -> int:
        root = TrieNode()

        for num in nums:
            curr = root
            for b in range(31, -1, -1):
                bit = (num >> b) & 1
                if bit not in curr.children:
                    curr.children[bit] = TrieNode()

                curr = curr.children[bit]

        res = 0

        for num in nums:
            curr = root
            xor = 0

            for b in range(31, -1, -1):
                bit = (num >> b) & 1
                opposite = 1 - bit
                if opposite in curr.children:
                    curr = curr.children[opposite]
                    xor |= (1 << b)
                else:
                    curr = curr.children[bit]

            res = max(res, xor)

        return res
