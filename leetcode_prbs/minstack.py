#Leecode 115 Minstack
#Design a stack that supports push, pop, top, and retrieving the minimum element in constant time. Implement the MinStack class:
#MinStack() initializes the stack object.
#void push(int val) pushes the element val onto the stack.
#void pop() removes the element on the top of the stack.
#int top() gets the top element of the stack.
#int getMin() retrieves the minimum element in the stack.
#You must implement a solution with O(1) time complexity for each function.
#Input ["MinStack","push","push","push","getMin","pop","top","getMin"]
#[[],[-2],[0],[-3],[],[],[],[]]
#Output
#[null,null,null,null,-3,null,0,-2]

# Approach : Since the constraint here is to solve it in constant O(1) time, one array will not work since the time complexity can be O(n) for popping the last element iterating thru the length of the array. So we can use 2 arrays for this purpose, the second  to track the location on the miinum element in the array.
# An extra stack to store the minimums
# Time complexity O(1)
# Space Complexity O(n)

class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_stack:
            self.min_stack.append(val)
        else:
            current_min = min(val, self.min_stack[-1])
            self.min_stack.append(current_min)

    def pop(self) -> None:
        if self.stack:
            self.stack.pop()
            self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
