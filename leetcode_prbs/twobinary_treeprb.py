#Leetcode 1305. All Elements in Two Binary Search Trees
#Given two binary search trees root1 and root2, return a list containing all the integers from both trees sorted in ascending order.
#Time Complexity - Time: O(n + m) where n,m are nodes in tree1 & tree2
#Space (stacks): O(h1 + h2) h1 and h2 are height of tree1 & tree2

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


    def getAllElements(self, root1: TreeNode, root2: TreeNode) -> list[int]:
        stack1, stack2 = [], []
        result = []
        node1, node2 = root1, root2

        while stack1 or stack2 or node1 or node2:
            while node1:
                stack1.append(node1)
                node1 = node1.left
            while node2:
                stack2.append(node2)
                node2 = node2.left

            if not stack2 or (stack1 and stack1[-1].val <= stack2[-1].val):
                node1 = stack1.pop()
                result.append(node1.val)
                node1 = node1.right
            else:
                node2 = stack2.pop()
                result.append(node2.val)
                node2 = node2.right

        return result


