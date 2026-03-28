# Problem Calculate max depth
#104. Maximum Depth of Binary Tre
# Given the root of a binary tree, return its maximum depth.

A binary tree's maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.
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
