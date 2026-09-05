#Leetcode 563 Given the root of a binary tree, return the sum of every tree node's tilt.
#The tilt of a tree node is the absolute difference between the sum of all left subtree node values and all right subtree node values. If a node does not have a left child, then the sum of the left subtree node values is treated as 0. The rule is similar if the node does not have a right child.
#Example 1:
#Input: root = [1,2,3]
#Output: 1
#Time complexity - O(n)
#Space complexity - O(h)

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def findTilt(self, root: TreeNode):
        self.total_tilt = 0

        def subtree_sum(node):
            if not node:
                return 0
            left_sum = subtree_sum(node.left)
            right_sum = subtree_sum(node.right)

            self.total_tilt += abs(left_sum - right_sum)     
            return node.val + left_sum + right_sum
        subtree_sum(root)
        return self.total_tilt
