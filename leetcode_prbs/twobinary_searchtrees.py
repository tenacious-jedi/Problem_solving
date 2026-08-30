#Leetcode# 1305. All Elements in Two Binary Search Trees
#Given two binary search trees root1 and root2, return a list containing all the integers from both trees sorted in ascending order.
#Example 1:
#Input: root1 = [2,1,4], root2 = [1,0,3]
#Output: [0,1,1,2,3,4]

def leafSimilar(self, root1: TreeNode, root2: TreeNode) -> bool:
        def dfs(node, leaves):
            if not node:
                return
            if not node.left and not node.right:
                leaves.append(node.val)
                return
            dfs(node.left, leaves)
            dfs(node.right, leaves)

        leaves1 = []
        leaves2 = []
        dfs(root1, leaves1)
        dfs(root2, leaves2)

        return leaves1 == leaves2
