# Leetcode 124. Binary Tree Maximum Path Sum
#A path in a binary tree is a sequence of nodes where each pair of adjacent nodes in the sequence has an edge connecting them. A node can only appear in the sequence at most once. Note that the path does not need to pass through the root.
#The path sum of a path is the sum of the node's values in the path.
#Given the root of a binary tree, return the maximum path sum of any non-empty path.
#Example 1:
#Input: root = [1,2,3]
#Output: 6
#Explanation: The optimal path is 2 -> 1 -> 3 with a path sum of 2 + 1 + 3 = 6.
#Time Complexity- O(n) n number of nodes
#Space Complexity- O(h) h is height of tree

def max_path_sum(root):
    max_sum = [float('-inf')] 
    def dfs(node):
        if not node:
            return 0

        left = max(dfs(node.left), 0)
        right = max(dfs(node.right), 0)

        current_path_sum = node.val + left + right
        max_sum[0] = max(max_sum[0], current_path_sum)  

        return node.val + max(left, right)
    dfs(root)
    return max_sum[0]
