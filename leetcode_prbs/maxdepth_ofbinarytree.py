# Problem Calculate max depth
#104. Maximum Depth of Binary Tre
# Given the root of a binary tree, return its maximum depth.
#A binary tree's maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.
#Also check if binary tree is symmetrical, This means the left subtree is a direct mirror
# reflection of the right subtree, with node values matching at every level

import collections

class Node():
    def __init__(self, val, leftnum):
        self.left = None
        self.right = None
        self.val = val
        self.leftnum = leftnum

def maxDepth(node):
    if (node== None) :
        return 0
    else :
        lDepth = maxDepth(node.left)
        rDepth = maxDepth(node.right)
    return(max(lDepth, rDepth) + 1)


#function to check if tree is symmetrical
def isSymmetrical(node):
    if node is None:
        return True
    else:
        return IsMirror(node, node)

def IsMirror(root1, root2):
    # If both trees are empty, then they are mirror images
    if root1 is None and root2 is None:
        return True

    if (root1 is not None and root2 is not None):
        if root1.val == root2.val:
            return (IsMirror(root1.left, root2.right) and
                    IsMirror(root1.right, root2.left))
    return False
