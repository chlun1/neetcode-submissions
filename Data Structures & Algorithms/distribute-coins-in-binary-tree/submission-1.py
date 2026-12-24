# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def distributeCoins(self, root: Optional[TreeNode]) -> int:
        if not root:
            return []
            
        curr = root
        stack = []
        res = 0
        coins = {}
        last_visited = None
        
        while curr or stack:
            while curr:
                stack.append(curr)
                curr = curr.left
            curr = stack[-1]
            if curr.right and last_visited != curr.right:
                curr = curr.right
            else:
                left = coins.get(curr.left, 0)
                right = coins.get(curr.right, 0)
                res += abs(left) + abs(right)
                coins[curr] = curr.val + left + right - 1

                last_visited = stack.pop()
                curr = None
                
        return res
