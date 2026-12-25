class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stack = []
        combos = []
        # rules of backtracking
            # 3 open, 3 close
            # close < open <= n

            # if open < n, add open
            # if closed < open, add closed
            # done when n == open == closed
        
        # recursion
        def backtrack(openN, closedN):

            # base case, its done so we add to combos
            if n == openN == closedN:
                combos.append("".join(stack))

            if openN < n:
                stack.append("(")
                backtrack(openN + 1, closedN)
                stack.pop()     # pop the character we js added after its done back tracking
            
            if closedN < openN:
                stack.append(")")
                backtrack(openN, closedN + 1)
                stack.pop()
        
        backtrack(0, 0)
        return combos