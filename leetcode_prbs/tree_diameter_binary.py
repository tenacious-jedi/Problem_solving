#543. Diameter of Binary Tree
#Given the root of a binary tree, return the length of the diameter of the tree.
#The diameter of a binary tree is the length of the longest path between any two nodes in a tree. This path may or may not pass through the root.
#The length of a path between two nodes is represented by the number of edges between them.

def diameterOfBinaryTree(root):
    diameter = 0

    def dfs(node):
        nonlocal diameter
        if not node:
            return 0
        left_height = dfs(node.left)
        right_height = dfs(node.right)
        diameter = max(diameter, left_height + right_height)
        return 1 + max(left_height, right_height)

    dfs(root)
    return diameter


