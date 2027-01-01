# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        #bfs?
        if not root:
            return []
        res = [root.val]
        q = deque()
        q.append(root)

        while q:
            level = []
            for _ in range(len(q)):
                curr = q.popleft()
                #print(curr.val)
                if curr.left:
                    level.append(curr.left)
                if curr.right:
                    level.append(curr.right)
            if level:
                res.append(level[-1].val)
            q = deque(level)
        return res
        
        




        