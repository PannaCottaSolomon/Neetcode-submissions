# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        def bfs(root):
            if not root:
                return

            queue = deque([root])
            visited = set()
            ans = []
            while queue:
                temp = root.val

                for i in range(len(queue)):
                    node = queue.popleft()
                    visited.add(node.val)
                    temp = node.val

                    if node.left:
                        queue.append(node.left)
                    if node.right:
                        queue.append(node.right)
                
                ans.append(temp)
                
            return ans

        ans = bfs(root)
        return ans