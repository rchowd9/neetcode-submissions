# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        """
        Counts the number of 'good' nodes in the binary tree.
        A node is 'good' if on the path from the root to that node,
        there are no nodes with a value greater than it.
        """
        if root is None:
            return 0  # Empty tree has no good nodes

        def dfs(node: TreeNode, max_so_far: int) -> int:
            if node is None:
                return 0

            # Check if current node is 'good'
            good = 1 if node.val >= max_so_far else 0

            # Update max_so_far for the path
            new_max = max(max_so_far, node.val)

            # Recursively count good nodes in left and right subtrees
            return good + dfs(node.left, new_max) + dfs(node.right, new_max)

        return dfs(root, root.val)


# Example usage:
if __name__ == "__main__":
    # Build a sample tree:
    #       3
    #      / \
    #     1   4
    #    /   / \
    #   3   1   5
    root = TreeNode(3)
    root.left = TreeNode(1, TreeNode(3))
    root.right = TreeNode(4, TreeNode(1), TreeNode(5))

    sol = Solution()
    print("Number of good nodes:", sol.goodNodes(root))  # Expected output: 4
