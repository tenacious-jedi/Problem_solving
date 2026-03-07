# Problem Valid Parentheses
#20. Valid Parentheses
'''
#Problem-Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.
# Approach - Use a LIFO option like stack, onparsing an open brace put it on a stack, if not, pop top of stack and brace make a matched pair and check if part of matching set and return, else invalid.
'''
import string
import collections

def isBalanced(arr):
    openBrace = "({["
    matchBrace = [('(',')'),
                     ('[',']'),
                       ('{','}')]
    stack = []
    for brace in arr:
        if brace in openBrace:
            stack.append(brace)
        else:
            if len(stack) == 0:
                return False
            lastbrace = stack.pop()
            if (lastbrace,brace) not in matchBrace:
                return False
    return len(stack) == 0

def main():
    #Test inputs
    inputString = "[]{()}"
    inputString2 = "[{(])}"
    print (isBalanced(inputString2))
main()



