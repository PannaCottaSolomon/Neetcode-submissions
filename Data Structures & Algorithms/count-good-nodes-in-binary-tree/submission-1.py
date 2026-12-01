# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return

        def dfs(root, highest):
            if not root:
                return

            curr = 0
            if root.val >= highest:
                highest = root.val
                curr = 1

            left, right = 0, 0
            if root.left:
                left = dfs(root.left, highest)
            if root.right:
                right = dfs(root.right, highest)

            return left + right + curr

        ans = dfs(root, root.val)
        return ans