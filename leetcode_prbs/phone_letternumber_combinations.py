#17. Letter Combinations of a Phone Number
#Given a string containing digits from 2-9 inclusive, return all possible letter combinations that the number could represent. Return the answer in any order.
#A mapping of digits to letters (just like on the telephone buttons) is given below. Note that 1 does not map to any letters.
# time complexity - O(4 ^ N) as the max digits assigned to a number can be 4 as the upper bound, and N is the number of digits in the phone number. 
# space comlexity - O(N)
#Approach - The problem asks for all possible combinations, which is a classic signal for a Backtracking (DFS) approach, You start with the first digit and pick a letter. You move to the next digit and pick another letter, continuing until you’ve processed all digits in the input string.
Once the length of your current combination matches the length of the input digits, you’ve found a valid combination.

class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return []
        phone_map = {
            "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"
        }
        results = []

        def dfs(index, current_path):
            if index == len(digits):
                results.append("".join(current_path))
                return
            letters = phone_map[digits[index]]
            
            for letter in letters:
                current_path.append(letter)
                dfs(index + 1, current_path)
                current_path.pop()
        dfs(0, [])
        return results
