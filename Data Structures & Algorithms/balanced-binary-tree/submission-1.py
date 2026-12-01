# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        """
        Determines if a binary tree is height-balanced.
        A tree is balanced if for every node, the height difference between
        left and right subtrees is at most 1.
        """

        def check_height(node: Optional[TreeNode]) -> int:
            # Base case: empty subtree has height 0
            if not node:
                return 0

            # Recursively check left subtree height
            left_height = check_height(node.left)
            if left_height == -1:  # Left subtree is unbalanced
                return -1

            # Recursively check right subtree height
            right_height = check_height(node.right)
            if right_height == -1:  # Right subtree is unbalanced
                return -1

            # If height difference > 1, tree is unbalanced
            if abs(left_height - right_height) > 1:
                return -1

            # Return height of current subtree
            return max(left_height, right_height) + 1

        # If check_height returns -1, tree is unbalanced
        return check_height(root) != -1
        