# 22. Generate Parentheses
#Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses.
#Example 1:
#Input: n = 3
#Output: ["((()))","(()())","(())()","()(())","()()()"]
#Approach - since we are looking for all possible comibations, looks like best optimal solution would be a dfs (backtacking) solution.
#Time complexity - O(2^(2n)) = O(4^n)
#Space - O(n)

def generateParenthses(num):
    result = []
    
    def dfs(current, open_num, close_num):
        if len(current) == 2 * num:
            result.append(current)
            return
        if open_num < num:
            dfs(current + "(", open_num + 1, close_num)
        if close_num < open_num:
            dfs(current + ")", open_num, close_num + 1)
    dfs("", 0, 0)
    return result
