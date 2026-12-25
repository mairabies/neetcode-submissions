class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [] # (i, temp)
        dailyTemps = [0] * len(temperatures)


        for i, temp in enumerate(temperatures):
            while stack and temp > stack[-1][1]:
                stackI, stackT = stack.pop()
                dailyTemps[stackI] = i - stackI
            stack.append((i, temp))
    
        return dailyTemps
