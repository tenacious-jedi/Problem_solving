#979. Distribute Coins in Binary Tree
#You are given the root of a binary tree with n nodes where each node in the tree has node.val coins. There are n coins in total throughout the whole tree. In one move, we may choose two adjacent nodes and move one coin from one node to another. A move may be from parent to child, or from child to parent. Return the minimum number of moves required to make every node have exactly one coin
# Approach -Each edge’s count depends on the subtree below it, so compute needs to be bottom-up. The best traversal for this is the postorder, where children of a subtree, get traversed before the root. A subtree’s excess is its own node’s excess plus its children’s excess. 

import math
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
    
    def distributeCoins(root):
        moves=0
        def DFS(node):
            nonlocal moves
            if not node:
                return 0
            left_excess = DFS(node.left)
            right_excess = DFS(node.right)
            moves += abs(left_excess) + abs(right_excess)
            return node.val - 1 + left_excess + right_excess
    
        DFS(root)
        return moves
