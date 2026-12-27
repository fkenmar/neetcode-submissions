class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        stack = []
        res = [0] * n 
        for i,temp in enumerate(temperatures):
            while stack and temp > temperatures[stack[-1]]:
                val = stack.pop()
                res[val] = i - val
            stack.append(i)
        return res
            

        