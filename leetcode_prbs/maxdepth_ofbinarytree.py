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
