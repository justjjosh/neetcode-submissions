# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        #now that we have a node, swap the childen(branches of that node)
        root.left, root.right = root.right, root.left

        #recursive case; go ahead and invert the left tree and then do the same for the right as well
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root



        