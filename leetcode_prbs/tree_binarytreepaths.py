# 257. Binary Tree Paths 
# Given the root of a binary tree, return all root-to-leaf paths in any order. A leaf is a node with no children.
#Example 1:
#Input: root = [1,2,3,null,5]
#Output: ["1->2->5","1->3"]

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def binaryTreePaths(self, root):
        if not root:
            return []
        results = []
        
        def dfs(node, path):
            if not node.left and not node.right:
                results.append(path)
                return
            if node.left:
                dfs(node.left, path + "->" + str(node.left.val))
            if node.right:
                dfs(node.right, path + "->" + str(node.right.val))
        
        dfs(root, str(root.val))
        return results


# /*
#  Compute the "maxDepth" of a tree -- the number of nodes along the longest path from the root node down to the farthest leaf node.
# */
# Time complexity- O(n) n- # of nodes
# Space complexity- O(n)
    def maxDepth(node):
    	if (node== None) :
     	   return 0
    	else :
        	if node.left:
            		print (node.left.val)
        	lDepth = maxDepth(node.left)
        	rDepth = maxDepth(node.right)
   	 print (lDepth)
	#print (rDepth)
    	return(max(lDepth, rDepth) + 1)

