# 40. Combination Sum II
#Given a collection of candidate numbers (candidates) and a target number (target), find all unique combinations in candidates where the candidate numbers sum to target. Each number in candidates may only be used once in the combination Note: The solution set must not contain duplicate combinations.
#Example 1: Input: candidates = [10,1,2,7,6,1,5], target = 8
#Output: 
#[
#[1,1,6],
#[1,2,5],
#[1,7],
#[2,6]
#]
# Time complexity - O(2ⁿ)
# Space complexity - O(n)

def combinationSum2(candidates, target):
    candidates.sort()
    result = []
    path = []
    
    def backtrack(start, remaining):
        if remaining == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break
            if i > start and candidates[i] == candidates[i - 1]:
                continue
            
            path.append(candidates[i])
            backtrack(i + 1, remaining - candidates[i])  
            path.pop()
    
    backtrack(0, target)
    return result
